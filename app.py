import streamlit as st
import requests

# ... (rest of your code)

if st.button("Send"):
    # Create the payload with the key 'message'
    payload = {"message": user_input} 
    
    # Send the request
    response = requests.post("http://127.0.0.1:8000/chat", json=payload)
    
    if response.status_code == 200:
        answer = response.json().get("response")
        st.write(answer)
    else:
        st.error(f"Error: {response.status_code} - {response.text}")