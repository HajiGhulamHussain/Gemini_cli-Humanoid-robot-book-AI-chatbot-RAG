from fastapi import APIRouter, Depends, HTTPException
from app.models.schemas import ChatRequest, ChatResponse
from app.agents.textbook_agent import TextbookAgent
from app.services.embedding import EmbeddingService
from app.database.qdrant import QdrantClientService
from app.core.config import settings

router = APIRouter()

# Dependency to get a singleton instance of the TextbookAgent
# This ensures the agent and its services are initialized once
def get_textbook_agent() -> TextbookAgent:
    embedding_service = EmbeddingService(openai_api_key=settings.OPENAI_API_KEY)
    qdrant_service = QdrantClientService(
        host=settings.QDRANT_HOST,
        port=settings.QDRANT_PORT,
        api_key=settings.QDRANT_API_KEY
    )
    agent = TextbookAgent(
        openai_api_key=settings.OPENAI_API_KEY,
        embedding_service=embedding_service,
        qdrant_service=qdrant_service
    )
    return agent

@router.post("/chat", response_model=ChatResponse)
async def chat_with_agent(request: ChatRequest, agent: TextbookAgent = Depends(get_textbook_agent)):
    """
    Receives a user question and language, queries the textbook agent for an answer,
    and returns the answer with relevant sources.
    """
    try:
        response = agent.answer_question(request.question, locale=request.language)
        return ChatResponse(answer=response['answer'], sources=response['sources'])
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {e}")
