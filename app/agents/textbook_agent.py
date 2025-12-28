from typing import Dict, Any

class TextbookAgent:
    def __init__(self, embedding_service, qdrant_service):
        self.embedding_service = embedding_service
        self.qdrant_service = qdrant_service

    async def answer_question(
        self,
        question: str,
        locale: str = "en",
        top_k: int = 5
    ) -> Dict[str, Any]:

        embedding = self.embedding_service.generate_embedding(question)
        results = self.qdrant_service.search_vectors(embedding, top_k)

        context = results[0]["payload"]["chunk_text"]

        return {
            "answer": f"Answer based on context: {context}",
            "sources": [
                f"{results[0]['payload']['chapter_title']} - {results[0]['payload']['source_file']}"
            ]
        }



# from typing import Dict, Any
# from agents import Agent, Runner, OpenAIChatCompletionsModel, AsyncOpenAI
# from app.services.embedding import EmbeddingService
# from app.database.qdrant import QdrantClientService
# from app.core.config import settings

# # Async Gemini client setup
# client = AsyncOpenAI(
#     api_key=settings.GEMINI_API_KEY,
#     base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
# )

# # Model wrapper
# MODEL = OpenAIChatCompletionsModel(
#     model="gemini-2.5-flash",
#     openai_client=client
# )

# class TextbookAgent:
#     def __init__(self, embedding_service: EmbeddingService, qdrant_service: QdrantClientService):
#         self.embedding_service = embedding_service
#         self.qdrant_service = qdrant_service

#         self.agent_name = "Physical AI Textbook Assistant"
#         self.instructions = (
#             "You are a highly knowledgeable AI assistant specializing in Physical AI and Humanoid Robotics. "
#             "Answer ONLY from the context provided below. Cite chapter and source file for every info. "
#             "Keep answers concise and to the point."
#         )

#         self.agent = Agent(
#             name=self.agent_name,
#             instructions=self.instructions,
#             model=MODEL
#         )

#     async def answer_question(self, question: str, locale: str = "en", top_k: int = 5) -> Dict[str, Any]:
#         question_embedding = self.embedding_service.generate_embedding(question)
#         if not question_embedding:
#             return {"answer": "Error: Could not generate embedding.", "sources": []}

#         filters = {"locale": locale}
#         search_results = self.qdrant_service.search_vectors(
#             query_vector=question_embedding,
#             limit=top_k,
#             filters=filters
#         )

#         if not search_results:
#             return {"answer": "No relevant info found in textbook.", "sources": []}

#         context_texts = []
#         unique_sources = set()
#         for hit in search_results:
#             payload = hit["payload"]
#             context_texts.append(payload["chunk_text"])
#             unique_sources.add((payload["chapter_title"], payload["source_file"]))

#         context_str = "\n\n".join(context_texts)
#         formatted_sources = [f"Chapter: {c}, Source: {f}" for c, f in unique_sources]

#         full_question = f"{self.instructions}\n\nContext:\n{context_str}\n\nUser Question: {question}"

#         try:
#             answer = await Runner.run(self.agent, full_question)
#             return {"answer": answer, "sources": formatted_sources}
#         except Exception as e:
#             print("Error running Gemini Agent:", e)
#             return {"answer": "Error generating response.", "sources": []}

# # 🔹 Standalone test
# if __name__ == "__main__":
#     import asyncio
#     from app.database.qdrant import QdrantClientService

#     embedding_service = EmbeddingService()
#     qdrant_service = QdrantClientService(
#         host=settings.QDRANT_HOST,
#         port=settings.QDRANT_PORT,
#         api_key=settings.QDRANT_API_KEY
#     )

#     agent = TextbookAgent(embedding_service, qdrant_service)

#     async def test():
#         question = "Physical AI kya hoti hai?"
#         response = await agent.answer_question(question, locale="en")
#         print("Question:", question)
#         print("Answer:", response["answer"])
#         print("Sources:", response["sources"])

#     asyncio.run(test())

