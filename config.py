import pathlib as pl

# LLM Backend 

LLM_BASE_URL = "http://127.0.0.1:1234/v1"
CHAT_MODEL = "openai/gpt-oss-20b"
EMBEDDING_MODEL = "text-embedding-embeddinggemma-300m-qat"

# Paths 
FOLDER_PATH = pl.Path(__file__).parent
EMBEDDINGS_PATH = FOLDER_PATH/"Data"/"embeddings"
NOTES_PATH = FOLDER_PATH/"Data"/"notes"


# Security 

PDF_ALLOWED_PATHS = [pl.Path.home() /'Downloads', pl.Path.home() /'Documents'/"Jarvis"]


