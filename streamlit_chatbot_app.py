import streamlit as st
import os
import requests
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Gemini Chatbot", page_icon="🤖")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "gemini_key" not in st.session_state:
    st.session_state.gemini_key = os.getenv("GEMINI_API_KEY", "")

with st.sidebar:
    st.header("⚙️ Settings")

    api_key = st.text_input("Gemini API Key", 
                            value=st.session_state.gemini_key, 
                            type="password")
    st.session_state.gemini_key = api_key

    model_name = "models/gemini-2.0-flash"   # IMPORTANT: Works for all new API keys

    if st.button("Clear Chat"):
        st.session_state.messages = []

st.title("🤖 Gemini Chatbot")

for msg in st.session_state.messages:
    role = msg["role"]
    content = msg["content"]
    st.chat_message(role).write(content)

def generate_response(prompt):
    url = f"https://generativelanguage.googleapis.com/v1/{model_name}:generateContent"

    headers = {"Content-Type": "application/json"}
    params = {"key": st.session_state.gemini_key}
    payload = {
        "contents": [
            {"parts": [{"text": prompt}]}
        ]
    }

    res = requests.post(url, headers=headers, params=params, json=payload)

    try:
        return res.json()["candidates"][0]["content"]["parts"][0]["text"]
    except:
        return "API ERROR: " + res.text

user_input = st.chat_input("Ask something...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    bot_reply = generate_response(user_input)

    st.session_state.messages.append({"role": "assistant", "content": bot_reply})

    st.rerun()
