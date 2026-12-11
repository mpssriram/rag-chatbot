#System Imports
import ollama as llama

# Module Imports
import config as cfg
from functions import Tools as func
from rag_pipeline import RagSystem


memory = {}
count = 1


RAG = RagSystem()




while True:

    user_input = input("Enter your input: ")
    memory[f'user_query{count}'] = user_input
    
    if user_input.lower() == 'exit':
        break
    else:
        functions = func()
        

        available_tools = {
            'calculator': functions.calculator,
            'notes_search': functions.notes_search,
            'pdf_chunk_convertor':functions.pdf_chunk_convertor
        }

        response = llama.chat(
            model = cfg.CHAT_MODEL,
            messages = [
                    {"role": "system","content": """You are a helpful assistant.

                                    Use notes_search ONLY when the user explicitly asks to search
                                    their personal notes, PDFs, documents, or stored study material.

                                    Use calculator when mathematical calculation is required.

                                    Use pdf_chunk_convertor when user gives the file and tells to store it and u need to add file_name into the input as well 

                                    
                                    For normal questions, answer directly without calling any tool.
                                    """
                        },
                    {"role": "user","content": user_input}],
            tools = [available_tools[tool] for tool in available_tools]

            )

        tool_calls = response.message.tool_calls or []

        if tool_calls:
            
            for tool in response.message.tool_calls or []:
                functiony = available_tools.get(tool.function.name)

                if functiony:
                    tool_response = functiony(**tool.function.arguments)
                    response = functions.ollama_chat('You are the best formatter and summarizer of a tool response. You will summarize the tool response in a concise and clear manner. and do not print summary in the end ', f'Tool response: {tool_response}')
                    print(response.message.content)
                    memory[f'tool_response{count}'] =response.message.content

        else:
            print(response.message.content)
            memory[f'model_response{count}'] = response.message.content
            

    count += 1





