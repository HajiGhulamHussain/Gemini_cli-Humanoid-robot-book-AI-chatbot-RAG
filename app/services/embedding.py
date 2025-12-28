class EmbeddingService:
    def generate_embedding(self, text: str):
        if not text:
            return None
        # dummy vector
        return [0.1] * 384


# import openai
# from app.core.config import settings

# class EmbeddingService:
#     def __init__(self):
#         # Use OpenAI/Gemini API key from config
#         self.api_key = settings.GEMINI_API_KEY

#     def generate_embedding(self, text: str):
#         """
#         Dummy embedding generation for demonstration.
#         Replace with your real embedding logic (OpenAI, Cohere, etc.).
#         """
#         # Example: simple length-based vector
#         return [float(len(text)) / 10.0]

