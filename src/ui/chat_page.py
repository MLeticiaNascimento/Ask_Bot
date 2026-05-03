import streamlit as st
import os
from utils.validators import validate_user_message
from schemas.chat_request import ChatRequest
from services.ai_service import GeminiService

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
BOT_AVATAR = os.path.join(BASE_DIR, "assets", "bot.png")
USER_AVATAR = os.path.join(BASE_DIR, "assets", "user.png")


def load_custom_css():
    st.markdown("""
    <style>

    [data-testid="stAppViewContainer"] {
        background: linear-gradient(135deg, #edf4fc 0%, #d7e6f7 45%, #c4d8f2 100%);
    }

    .main .block-container {
        background: rgba(255,255,255,0.35);
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 8px 30px rgba(45,98,184,0.12);
        backdrop-filter: blur(8px);
        margin-top: 20px;
    }

    section[data-testid="stSidebar"]{
        background: linear-gradient(180deg, #dbe7f5 0%, #bfd4ef 100%);
        border-right: 1px solid #aac4e6;
    }

    h1, h2, h3 {
        color: #2d62b8;
        font-family: 'Segoe UI', sans-serif;
    }

    html, body, [class*="css"] {
        font-family: 'Segoe UI', sans-serif;
    }

    .stChatMessage {
        background: rgba(255,255,255,0.88);
        border-radius: 18px;
        padding: 15px;
        margin-bottom: 14px;
        box-shadow: 0 6px 18px rgba(0,0,0,0.08);
        border: 1px solid rgba(255,255,255,0.5);
    }

    .stChatInputContainer {
        background: rgba(255,255,255,0.65);
        border-top: 1px solid #c4d8f2;
        padding-top: 12px;
        backdrop-filter: blur(6px);
    }

    textarea {
        border-radius: 25px !important;
        border: 1px solid #aac4e6 !important;
        background: rgba(255,255,255,0.95) !important;
    }

    .stButton>button {
        background: linear-gradient(90deg, #2d62b8, #4f7fd1);
        color: white;
        border-radius: 12px;
        border: none;
        width: 100%;
    }

    .stButton>button:hover {
        color: white;
    }

    #MainMenu {visibility:hidden;}
    footer {visibility:hidden;}
    header {visibility:hidden;}

    </style>
    """, unsafe_allow_html=True)


def render_sidebar():
    with st.sidebar:
        st.image(BOT_AVATAR, width=100)
        st.markdown("## AskBot")
        st.caption("Your AI Chat Companion")

        st.markdown("---")
        st.markdown("### ⚙ Tech Stack")
        st.write("• Python")
        st.write("• Streamlit")
        st.write("• Gemini API")
        st.write("• OOP")

        st.markdown("---")
        st.success("● Gemini AI Connected")

        st.metric("Messages", len(st.session_state.messages))

        st.markdown("---")
        st.markdown("### 💡 Suggestions")
        st.caption("• Explain a concept")
        st.caption("• Summarize a text")
        st.caption("• Generate ideas")

        st.markdown("---")
        if st.button("🗑 Clear Conversation"):
            st.session_state.messages = [
                {
                    "role": "assistant",
                    "content": "Hello! I'm AskBot. How can I help you today?"
                }
            ]
            st.rerun()


def render_chat_page(gemini_service: GeminiService):

    load_custom_css()

    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Hello! I'm AskBot. How can I help you today?"
            }
        ]

    render_sidebar()

    st.title("AskBot AI Assistant")
    st.caption("Your intelligent conversation companion powered by Gemini API")

    for message in st.session_state.messages:

        if message["role"] == "user":
            with st.chat_message("user", avatar=USER_AVATAR):
                st.markdown(message["content"])
        else:
            with st.chat_message("assistant", avatar=BOT_AVATAR):
                st.markdown(message["content"])

    user_input = st.chat_input("Type your message here...")

    if user_input:

        if not validate_user_message(user_input):
            st.warning("Please type your message.")
            return

        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        with st.chat_message("user", avatar=USER_AVATAR):
            st.markdown(user_input)

        chat_request = ChatRequest(user_input)

        with st.spinner("AskBot is thinking..."):
            chat_response = gemini_service.generate_response(chat_request)

        bot_answer = chat_response.answer

        st.session_state.messages.append({
            "role": "assistant",
            "content": bot_answer
        })

        with st.chat_message("assistant", avatar=BOT_AVATAR):
            st.markdown(bot_answer)