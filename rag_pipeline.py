# System Imports 
import os
import json 

# Module Imports
import config as cfg
from llm_client import client 

class RagSystem():

    def create_embeddings(self,text:str):
        """ Helps in creating Embeddings for the Chunks"""
        response = client.embeddings.create(
            model = cfg.EMBEDDING_MODEL,
            input = text
        )

        return response.data[0].embedding

    def compare_cosine_similarity(self,vector1, vector2):
        """ Helps in finding similarity between 2 points or Chunks"""
        dot_product = sum(a * b for a, b in zip(vector1, vector2))
        magnitude1 = sum(a ** 2 for a in vector1) ** 0.5
        magnitude2 = sum(b ** 2 for b in vector2) ** 0.5

        if magnitude1 == 0 or magnitude2 == 0:
            return 0.0

        return dot_product / (magnitude1 * magnitude2)

    def ingest_notes(self,folder_path:str):
            """Helps in converting files into Vectors"""
    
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
    
                                embedding = self.create_embeddings(paragraph)
    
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
    
    
            json_file_path = os.path.join(cfg.EMBEDDINGS_PATH, 'ingested_data.json')
            try:
                with open(json_file_path, 'w', encoding='utf-8') as json_file:
                    json.dump(data, json_file, ensure_ascii=False, indent=4)
                return f"Ingested data saved to {json_file_path}"
            except Exception as e:
                return f"Error saving ingested data to JSON: {e}"


    def create_chunks(self,text,window_size:int,overlap:int):
            """Helps in breaking down of huge paragraphs to small ones"""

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
    RAG = RagSystem()
    print(RAG.create_chunks(['This', 'is', 'a', 'sample', 'text', 'for', 'chunking', 'and', 'testing', 'the', 'functionality'], 5, 2))
    print(RAG.create_embeddings('hello'))






    


