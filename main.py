from fastapi import FastAPI
from pydantic import BaseModel
import google.generativeai as genai

app = FastAPI()

genai.configure(api_key="AIzaSyAJDQ_oxQYIRGRL-W8ktZkR3WDbQHA9cyg")
model = genai.GenerativeModel('gemini-1.5-flash')

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
async def chat_with_ai(request: ChatRequest):
    response = model.generate_content(request.prompt)
    return {"response": response.text}