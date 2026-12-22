#System Imports
import json 

# Module Imports
import config as cfg
from functions import Tools, ToolDescription
from rag_pipeline import RagSystem
from llm_client import client 
import system_prompts as prompts


memory = {}
count = 1

# variables set 
RAG = RagSystem()
summary_prompt = prompts.SUMMARY_PROMPT
main_prompt = prompts.MAIN_PROMPT




while True:

    user_input = input("Enter your input: ").lower()
    memory[f'user_query{count}'] = user_input
    
    if user_input == 'exit':
        print('Goodbye')
        break
    else:
        functions = Tools()
        

        available_tools = {
            'calculator': functions.calculator,
            'notes_search': functions.notes_search,
            'convert_pdf':functions.convert_pdf,
            'open_tools' :functions.open_tools
        }

        response = client.chat.completions.create(
            model = cfg.CHAT_MODEL,
            messages = [{"role": "system","content": main_prompt},{"role": "user","content": user_input}],
            tools = ToolDescription.SCHEMAS,
            temperature=0.2

            )

        tool_calls = response.choices[0].message.tool_calls or []

        if tool_calls:
            
            for tool in response.choices[0].message.tool_calls or []:
                functiony = available_tools.get(tool.function.name)

                if functiony:
                    try:
                        argument = json.loads(tool.function.arguments)

                        tool_response = functiony(**argument)
                    except json.JSONDecodeError:
                        tool_response = "Error:the tool arguments were not valid JSON."
                    except TypeError as e:
                        tool_response = f"Error:arguments for the tool for tool:{tool.function.name} : {e}"
                    except Exception as e:
                        tool_response = f'Error:while running the tool for tool: {tool.function.name}:{e}'

                    
                    response = functions.lm_studio(summary_prompt, f'Question : {user_input} \n Tool response: {tool_response}')
                    print(response.choices[0].message.content)
                    memory[f'tool_response{count}'] =response.choices[0].message.content

        else:
            print(response.choices[0].message.content)
            memory[f'model_response{count}'] = response.choices[0].message.content
            

    count += 1





