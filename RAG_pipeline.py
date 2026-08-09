import ollama as LLama
import config as cfg
import os
from pypdf import PdfReader
from tool_helper import tool_helpers as tools

import json


class RAG_system():

    def embeddings(self,text:str):
        response = LLama.embed(
            model = cfg.embeddings_model,
            input = text
        )

        return response['embeddings'][0]

    def cosine_similarity(self,vector1, vector2):
        dot_product = sum(a * b for a, b in zip(vector1, vector2))
        magnitude1 = sum(a ** 2 for a in vector1) ** 0.5
        magnitude2 = sum(b ** 2 for b in vector2) ** 0.5

        if magnitude1 == 0 or magnitude2 == 0:
            return 0.0

        return dot_product / (magnitude1 * magnitude2)

    def ingesting(self,folder_path:str):
    
            data = []
    
            for filename in os.listdir(folder_path):
                file_path = os.path.join(folder_path, filename)
    
                if os.path.isfile(file_path):
                    try:
                        with open(file_path, 'r', encoding='utf-8') as file:
                            content = file.read()
    
                            paragraphs = content.split('\n\n')
                            count = 0
                            for paragraph in paragraphs:
                                paragraph = paragraph.strip() 

                                if not paragraph:
                                    continue
    
                                embedding = self.embeddings(paragraph)
    
                                record = {
                                    'source' : filename,
                                    'chunk_id' : count,
                                    'text' : paragraph,
                                    'embedding' : embedding
                                }
                                data.append(record)
                                count += 1
    
                    except Exception as e:
                        print(f"Error reading file {filename}: {e}")
                        continue
    
    
            json_file_path = os.path.join(cfg.embedding_folder_path, 'ingested_data.json')
            try:
                with open(json_file_path, 'w', encoding='utf-8') as json_file:
                    json.dump(data, json_file, ensure_ascii=False, indent=4)
                return f"Ingested data saved to {json_file_path}"
            except Exception as e:
                return f"Error saving ingested data to JSON: {e}"


    def chunk_creator(self,text,window_size:int,overlap:int):

            result = []
            step = window_size - overlap

            if overlap >= window_size:
                return 'Overlap must be smaller than window size.'
            

            for i in range(0,len(text),step):
                current_window = []
                for j in range(window_size):
                    if i + j < len(text):
                        current_window.append(text[i + j])
                chunk = ' '.join(current_window)
                result.append(chunk)

                if i + window_size >= len(text):
                    break

            return result


if __name__ == '__main__':
    RAG = RAG_system()
    print(RAG.chunk_creator(['This', 'is', 'a', 'sample', 'text', 'for', 'chunking', 'and', 'testing', 'the', 'functionality'], 5, 2))





    


