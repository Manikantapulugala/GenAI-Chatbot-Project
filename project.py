import os
import streamlit as st
from google import genai
from dotenv import load_dotenv


load_dotenv()

os.environ["GOOGLE_API_KEY"] = os.getenv("gemini_key")

if "client" not in st.session_state:
    st.session_state.client = genai.Client()

client = st.session_state.client

system_prompt = """You are FinAssist AI, a professional financial advisor.
Provide clear and practical financial guidance on budgeting, savings, investments, loans, and taxation.
Respond in only 2–3 concise sentences.
Avoid guarantees and briefly mention risks when discussing investments.
Maintain a professional tone."""

st.title("💰 Financial Intelligence Assistant")
st.write("Your AI Financial Advisor")

if "chat_session" not in st.session_state:
    st.session_state.chat_session = client.chats.create(
        model = "gemini-2.5-flash",
        config = genai.types.GenerateContentConfig(
            system_instruction = system_prompt
        )
    )

if "messages" not in st.session_state:
    st.session_state.messages = []

print(st.session_state)

for role, text in st.session_state.messages:
    if role == "user":
        st.markdown(f"👤 *You:* {text}")
    else:
        st.markdown(f"🤖 *Bot:* {text}")

user_input = st.chat_input("Ask anything about financial...")

if user_input:
    st.session_state.messages.append(("user", user_input))

    # send message safily
    chat = st.session_state.chat_session
    response = chat.send_message(user_input)

    bot_reply = response.text
    st.session_state.messages.append(("Bot", bot_reply))

    st.rerun()

