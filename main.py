#System Imports
import json 

# Module Imports
import config as cfg
from functions import Tools, ToolDescription
from rag_pipeline import RagSystem
from llm_client import client 


memory = {}
count = 1


RAG = RagSystem()




while True:

    user_input = input("Enter your input: ")
    memory[f'user_query{count}'] = user_input
    
    if user_input.lower() == 'exit':
        break
    else:
        functions = Tools()
        

        available_tools = {
            'calculator': functions.calculator,
            'notes_search': functions.notes_search,
            'convert_pdf':functions.convert_pdf
        }

        response = client.chat.completions.create(
            model = cfg.CHAT_MODEL,
            messages = [
                    {"role": "system","content": """You are a helpful assistant.

                                    Use notes_search ONLY when the user explicitly asks to search
                                    their personal notes, PDFs, documents, or stored study material.

                                    Use calculator when mathematical calculation is required.

                                    Use convert_pdf when user gives the file and tells to store it and u need to add file_name into the input as well 

                                    
                                    For normal questions, answer directly without calling any tool.
                                    """
                        },
                    {"role": "user","content": user_input}],
            tools = ToolDescription.SCHEMAS

            )

        tool_calls = response.choices[0].message.tool_calls or []

        if tool_calls:
            
            for tool in response.choices[0].message.tool_calls or []:
                functiony = available_tools.get(tool.function.name)

                if functiony:
                    argument = json.loads(tool.function.arguments)
                    tool_response = functiony(**argument)
                    response = functions.lm_studio('You are the best formatter and summarizer of a tool response. You will summarize the tool response in a concise and clear manner. and do not print summary in the end ', f'Tool response: {tool_response}')
                    print(response.choices[0].message.content)
                    memory[f'tool_response{count}'] =response.choices[0].message.content

        else:
            print(response.choices[0].message.content)
            memory[f'model_response{count}'] = response.choices[0].message.content
            

    count += 1





