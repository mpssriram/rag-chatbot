# System Imports
import os 
import json 
import pathlib as pl 

# Module Imports
import config as cfg
from rag_pipeline import RagSystem
from supports import Supports
from llm_client import client
from file_access import FileAccess

# Variables set 
use_RAG = RagSystem()
use_support = Supports()

class Tools:
    
    def calculator(self,expression : str | None ):
        variable = expression.strip() if expression else ""

        if '+' in variable :
            numbers = variable.split('+')
            result = sum(map(float, numbers))

        elif '-' in variable :
            numbers = variable.split('-')
            result = float(numbers[0]) - sum(map(float, numbers[1:]))

        elif '*' in variable :
            numbers = variable.split('*')
            result = 1

            for num in numbers:
                result *= float(num)

        elif '/' in variable :
            numbers = variable.split('/')
            result = float(numbers[0])

            for num in numbers[1:]:
                result /= float(num)

        else:
            return "Invalid calculation"

        return result

    def notes_search(self,search_term : str |None):
        matches = []
        folder_path = cfg.EMBEDDINGS_PATH
        json_file_path = os.path.join(folder_path, 'ingested_data.json')

        query = search_term.strip() if search_term else ""

        query_embedding = use_RAG.create_embeddings(query)

        with open(f'{json_file_path}', 'r', encoding='utf-8') as file:
            data = json.load(file)

        for record in data:

            similarity = use_RAG.compare_cosine_similarity(query_embedding, record['embedding'])

            if similarity > 0.5:
                matches.append({
                                "source": record["source"],
                                "chunk_id": record["chunk_id"],
                                "text": record["text"],
                                "score": similarity
                            })



        matches.sort(key=lambda x: x["score"], reverse=True)

        return matches[:3]
    


    def lm_studio(self,content:str,input:str):
        response = client.chat.completions.create(
            model = cfg.CHAT_MODEL,
            messages = [
                {'role':'system','content':content},
                {'role':'user','content':f'User input: {input}'}
            ]
        )

        return response

    def convert_pdf(self,input : str ,file_name : str):

        if pl.Path(input).suffix.lower() != '.pdf':
            return 'only PDFs can be stored currently'

        if not FileAccess(file_name).is_allowed_path(input):
            return 'that folder is not allowed'

        if not pl.Path(input).exists():
            return "File not found."
        
        pages = use_support.break_pdf(input)




        for i in range(len(pages)):
            page = pages[i]
            result = use_RAG.create_chunks(page,90,30)
            for j in range(len(result)):
                chunk = result[j]
                use_support.create_file(file_name, chunk)


        use_RAG.ingest_notes(cfg.NOTES_PATH)
        return 'stored successfully'

class ToolDescription:

    SCHEMAS = [
        {
            "type" :'function',
            "function" :{
                "name": "calculator",
                "description": "does simple arithmetic",
                "parameters": {
                    "type": "object",
                    "properties":{
                        "expression" : { "type": "string", 'description': " e.g 35 + 40"}},
                    "required" : ["expression"]
                    }
                }
            },
        {
            "type" : "function",
            "function": {
                "name": "convert_pdf",
                "description":"helps in coverting pdf to notes",
                "parameters":{
                    "type":"object",
                    "properties":{
                        "input":     {"type": "string", "description": "Path to the PDF file"},
                        "file_name": {"type": "string", "description": "e.g. notes.pdf"}},
                    "required" : ["input","file_name"]
    
                }
            }
        },
        {
            "type" : "function",
            "function": {
                "name": "notes_search",
                "description":"helps in searching notes",
                "parameters":{
                        "type":"object",
                        "properties":{
                                "search_term": {"type": "string", "description": "What to look for"}},
                                "required" : ["search_term"]
                    }
                }}
        ]






        



        


    
        