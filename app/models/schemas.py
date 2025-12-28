from pydantic import BaseModel
from typing import List

class ChatRequest(BaseModel):
    question: str
    language: str = "en" # Default to English

class ChatResponse(BaseModel):
    answer: str
    sources: List[str]
