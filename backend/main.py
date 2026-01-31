from fastapi import FastAPI
from pydantic import BaseModel
import google.generativeai as genai

app = FastAPI()

genai.configure(api_key="AIzaSyAMiQt2T5tdRCGmhAt2UljYn05AQZYLrfE")
model = genai.GenerativeModel('gemini-1.5-flash')

class ChatRequest(BaseModel):
    prompt: str

@app.post("/chat")
async def chat_with_ai(request: ChatRequest):
    response = model.generate_content(request.prompt)
    return {"response": response.text}