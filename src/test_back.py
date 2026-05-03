from schemas.chat_request import ChatRequest
from services.ai_service import GeminiService

def test_terminal_chat():

    gemini_service = GeminiService()

    user_input = "hello"

    print("1 - criando request")

    chat_request = ChatRequest(user_input)

    print("2 - enviando para gemini")

    chat_response = gemini_service.generate_response(chat_request)

    print("3 - resposta bruta recebida:")
    print(chat_response)

    print("4 - tentando pegar answer")

    print(chat_response.answer)


test_terminal_chat()