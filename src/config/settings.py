import os 
from dotenv import load_dotenv

load_dotenv()

gemini_api_key = os.getenv("gemini_key")
model_name = "models/gemini-2.5-flash"