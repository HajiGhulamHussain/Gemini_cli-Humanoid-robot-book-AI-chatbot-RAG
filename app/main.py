from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class ChatRequest(BaseModel):
    message: str
    lang: str

@app.post("/api/v1/chat")
async def chat(req: ChatRequest):
    # Example AI response logic
    return {"response": f"AI response to '{req.message}' in {req.lang}"}
