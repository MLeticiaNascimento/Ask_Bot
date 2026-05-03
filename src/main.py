from ui.chat_page import render_chat_page
from services.ai_service import GeminiService


def main():
    gemini_service = GeminiService()
    render_chat_page(gemini_service)

if __name__ == "__main__":
 main()