import config as cfg
from pypdf import PdfReader
import os

class tool_helpers():

    def file_creator(self,file : str,content:str):
        _,filed = os.path.split(file)
        filed,_ = os.path.splitext(filed)
        filed += '.txt'


        file_path = os.path.join(cfg.pdf_storage_path, filed)

        with open(file_path, 'a', encoding='utf-8') as file:
            file.write(content + '\n\n') 

    


    def pdf_breaker(self,input_path:str):
            pages = []
            
            reader = PdfReader(input_path)
            length = len(reader.pages)
            print(f"Total number of pages: {length}")
            for i in range(length):
                page = reader.pages[i]
                text = page.extract_text().split()
                pages.append(text)

            return pages


     

    

    

                
               
        


        