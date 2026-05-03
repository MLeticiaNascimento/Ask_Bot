import google.generativeai as genai
from config.settings import gemini_api_key, model_name
from schemas.chat_response import ChatResponse
from schemas.chat_request import ChatRequest


class GeminiService:
    
    def __init__(self):
        genai.configure(api_key=gemini_api_key)
        self.model = genai.GenerativeModel(model_name)
    
    def generate_response(self, chat_request: ChatRequest) -> ChatResponse:
        response = self.model.generate_content(chat_request.message)
        return ChatResponse(answer=response.text)