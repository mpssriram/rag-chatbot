# System Imports
import ollama as LLama
import os 
import json 

# Module Imports
import config as cfg
from rag_pipeline import RagSystem
from supports import Supports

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
    


    def ollama_chat(self,content:str,input:str):
        response = LLama.chat(
            model = cfg.CHAT_MODEL,
            messages = [
                {'role':'system','content':content},
                {'role':'user','content':f'User input: {input}'}
            ]
        )

        return response

    def pdf_chunk_convertor(self,input,file_name):
        pages = use_support.break_pdf(input)

        for i in range(len(pages)):
            page = pages[i]
            result = use_RAG.create_chunks(page,90,30)
            for j in range(len(result)):
                chunk = result[j]
                use_support.create_file(file_name, chunk)


        use_RAG.ingest_notes(cfg.NOTES_PATH)
        return 'stored successfully'




        



        


    
        