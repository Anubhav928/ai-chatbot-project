import streamlit as st
import requests

st.set_page_config(page_title="AI Chatbot")
st.title("🤖 My First AI Bot")

user_input = st.chat_input("Ask me anything...")

if user_input:
    with st.chat_message("user"):
        st.markdown(user_input)

    backend_url = "http://127.0.0.1:8000/chat"
    payload = {"prompt": user_input}
    
    response = requests.post(backend_url, json=payload)
    answer = response.json().get("response")

    with st.chat_message("assistant"):
        st.markdown(answer)