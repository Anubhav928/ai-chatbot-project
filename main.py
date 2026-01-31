from fastapi import FastAPI
from pydantic import BaseModel
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

app = FastAPI()

# This defines what the "box" looks like
class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
async def chat(request: ChatRequest):
    model = genai.GenerativeModel("gemini-pro")
    # We use request.message because that's what the class above defines
    response = model.generate_content(request.message)
    return {"response": response.text}