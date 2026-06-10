from dotenv import load_dotenv
import os

load_dotenv()

print("CHAVE:", os.getenv("OLLAMA_API_KEY"))