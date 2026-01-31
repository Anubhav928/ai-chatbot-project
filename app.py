import streamlit as st
import requests

st.title("AI Chatbot")
user_input = st.text_input("Type your message:")

if st.button("Send"):
    if user_input:
        # The key here MUST be "message" to match the Backend's ChatRequest
        payload = {"message": user_input}
        
        try:
            response = requests.post("http://127.0.0.1:8000/chat", json=payload)
            
            # This is the part that crashes if the backend fails
            if response.status_code == 200:
                answer = response.json().get("response")
                st.write(answer)
            else:
                st.error(f"Server Error: {response.status_code}")
        except Exception as e:
            st.error(f"Connection Error: {e}")