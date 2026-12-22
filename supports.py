# System Imports
from pypdf import PdfReader
import os

# Module Imports
import config as cfg

class Supports():

    def create_file(self,file : str,content:str):
        """ Helps in creating a file"""
        _,filed = os.path.split(file)
        filed,_ = os.path.splitext(filed)
        filed += '.txt'


        file_path = os.path.join(cfg.NOTES_PATH, filed)

        with open(file_path, 'a', encoding='utf-8') as file:
            file.write(content + '\n\n') 

    


    def break_pdf(self,input_path:str):
            """ Helps in extracting info from pdfs"""
            pages = []
            
            reader = PdfReader(input_path)
            length = len(reader.pages)
            print(f"Total number of pages: {length}")
            for i in range(length):
                page = reader.pages[i]
                text = page.extract_text().split()
                pages.append(text)

            return pages


     

    

    

                
               
        


        