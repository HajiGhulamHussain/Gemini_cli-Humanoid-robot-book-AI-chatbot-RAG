# main.py
import os
import asyncio
from dotenv import load_dotenv

from app.util.markdown_parser import DocusaurusMarkdownParser
from app.services.embedding import EmbeddingService
from app.database.qdrant import QdrantClientService
from agents import Agent, Runner, OpenAIChatCompletionsModel, AsyncOpenAI

# ---------------------------
# Load environment variables
# ---------------------------
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
QDRANT_HOST = os.getenv("QDRANT_HOST", "localhost")
QDRANT_PORT = int(os.getenv("QDRANT_PORT", 6333))
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")

# ---------------------------
# Setup Gemini Async Client
# ---------------------------
client = AsyncOpenAI(
    api_key=GEMINI_API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

MODEL = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=client
)

# ---------------------------
# Textbook Agent
# ---------------------------
class TextbookAgent:
    def __init__(self, embedding_service: EmbeddingService, qdrant_service: QdrantClientService):
        self.embedding_service = embedding_service
        self.qdrant_service = qdrant_service

        self.agent_name = "Physical AI Textbook Assistant"
        self.instructions = (
            "You are a highly knowledgeable AI assistant specializing in Physical AI and Humanoid Robotics. "
            "Answer ONLY from the context provided below. Cite chapter and source file for every info. "
            "Keep answers concise and to the point."
        )

        self.agent = Agent(
            name=self.agent_name,
            instructions=self.instructions,
            model=MODEL
        )

    async def answer_question(self, question: str, locale: str = "en", top_k: int = 5):
        # Generate embedding
        question_embedding = self.embedding_service.generate_embedding(question)
        if not question_embedding:
            return {"answer": "Error: Could not generate embedding.", "sources": []}

        # Query Qdrant
        filters = {"locale": locale}
        search_results = self.qdrant_service.search_vectors(
            query_vector=question_embedding,
            limit=top_k,
            filters=filters
        )

        if not search_results:
            return {"answer": "No relevant info found in textbook.", "sources": []}

        # Prepare context
        context_texts = []
        unique_sources = set()
        for hit in search_results:
            payload = hit["payload"]
            context_texts.append(payload["chunk_text"])
            unique_sources.add((payload["chapter_title"], payload["source_file"]))

        context_str = "\n\n".join(context_texts)
        formatted_sources = [f"Chapter: {c}, Source: {f}" for c, f in unique_sources]

        # Construct full question
        full_question = f"{self.instructions}\n\nContext:\n{context_str}\n\nUser Question: {question}"

        # Run Agent async
        try:
            answer = await Runner.run(self.agent, full_question)
            return {"answer": answer, "sources": formatted_sources}
        except Exception as e:
            print("Error running Gemini Agent:", e)
            return {"answer": "Error generating response.", "sources": []}

# ---------------------------
# Textbook Indexing
# ---------------------------
def index_textbook(embedding_service, qdrant_service):
    parser = DocusaurusMarkdownParser()
    all_docs = parser.load_all_markdown_docs()
    if not all_docs:
        print("No markdown documents found. Exiting.")
        return

    all_embedded_chunks = []
    for doc in all_docs:
        embedded_chunks = embedding_service.process_document(doc)
        all_embedded_chunks.extend(embedded_chunks)

    if not all_embedded_chunks:
        print("No embedded chunks generated. Exiting.")
        return

    qdrant_service.recreate_collection(vector_size=1536)  # Match embedding size
    points_to_insert = []
    for chunk in all_embedded_chunks:
        points_to_insert.append({
            "id": chunk['chunk_id'],
            "vector": chunk['embedding'],
            "payload": {
                "chunk_text": chunk['chunk_text'],
                "source_file": chunk['source_file'],
                "chapter_title": chunk['chapter_title'],
                "section_title": chunk['section_title'],
                "page_url": chunk['page_url'],
                "locale": chunk['locale'],
                "order_in_document": chunk['order_in_document']
            }
        })

    qdrant_service.insert_vectors(points_to_insert)
    print(f"Indexed {len(all_embedded_chunks)} chunks into Qdrant.")

# ---------------------------
# Main
# ---------------------------
if __name__ == "__main__":
    embedding_service = EmbeddingService()
    qdrant_service = QdrantClientService(
        host=QDRANT_HOST,
        port=QDRANT_PORT,
        api_key=QDRANT_API_KEY
    )

    # 1️⃣ Index Textbook
    index_textbook(embedding_service, qdrant_service)

    # 2️⃣ Create agent
    agent = TextbookAgent(embedding_service, qdrant_service)

    # 3️⃣ Async test query
    async def test_query():
        question = "Physical AI kya hoti hai?"
        response = await agent.answer_question(question, locale="en")
        print("Question:", question)
        print("Answer:", response["answer"])
        print("Sources:", response["sources"])

    asyncio.run(test_query())
