from openai import OpenAI
import config as cfg 

client = OpenAI(
    base_url=cfg.LLM_BASE_URL,
    api_key='lm-studio'
)