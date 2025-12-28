class QdrantClientService:
    def __init__(self, host: str, port: int, api_key=None):
        self.host = host
        self.port = port
        self.api_key = api_key

    def search_vectors(self, query_vector, limit=5, filters=None):
        # dummy response
        return [
            {
                "payload": {
                    "chunk_text": "Physical AI is the integration of AI with physical systems.",
                    "chapter_title": "Introduction",
                    "source_file": "chapter1.pdf"
                }
            }
        ]






# import os
# from typing import List, Dict, Optional, Any
# from qdrant_client import QdrantClient, models

# class QdrantClientService:
#     def __init__(self, host: str = "localhost", port: Optional[int] = 6333, api_key: Optional[str] = None):
#         """
#         Initializes the Qdrant client. Can connect to a local instance or a cloud service.
#         """
#         if api_key:
#             # Cloud or remote Qdrant
#             self.client = QdrantClient(host=host, port=port, api_key=api_key)
#         else:
#             # Local Qdrant (usually on port 6333, or embedded if no host/port)
#             # For simplicity, connect to local or a provided host/port without API key
#             self.client = QdrantClient(host=host, port=port)
        
#         self.collection_name = "physical-ai-textbook"

#     def recreate_collection(self, vector_size: int = 1536, distance_metric: models.Distance = models.Distance.COSINE):
#         """
#         Recreates the Qdrant collection with specified vector parameters.
#         This will delete any existing collection with the same name.
#         """
#         print(f"Recreating collection '{self.collection_name}'...")
#         self.client.recreate_collection(
#             collection_name=self.collection_name,
#             vectors_config=models.VectorParams(size=vector_size, distance=distance_metric),
#             # Add payload schema definition here if using strict schema for creation
#             # Qdrant generally infers payload schema on first insert, but can be defined explicitly
#         )
#         print(f"Collection '{self.collection_name}' recreated.")

#     def insert_vectors(self, points: List[Dict]):
#         """
#         Inserts a list of vectors (points) into the collection.
#         Each point dict should contain 'id', 'vector', and 'payload'.
#         Payload should include: chapter, section, language, source_file, page_url.
#         """
#         if not points:
#             return
        
#         # Prepare points for insertion
#         qdrant_points = []
#         for point_data in points:
#             qdrant_points.append(models.PointStruct(
#                 id=point_data['id'],
#                 vector=point_data['vector'],
#                 payload=point_data['payload']
#             ))

#         self.client.upsert(
#             collection_name=self.collection_name,
#             wait=True,
#             points=qdrant_points
#         )
#         print(f"Inserted {len(points)} vectors into '{self.collection_name}'.")

#     def search_vectors(self, query_vector: List[float], limit: int = 5, filters: Optional[Dict[str, Any]] = None) -> List[Dict]:
#         """
#         Searches the collection for vectors similar to the query_vector.
#         Filters can be applied based on payload fields.
#         """
#         query_filter = None
#         if filters:
#             # Example filter structure: {"locale": "en", "chapter_title": "Physical AI"}
#             # Convert to Qdrant's Filter format
#             must_conditions = []
#             for key, value in filters.items():
#                 must_conditions.append(models.FieldCondition(
#                     key=key,
#                     range=None, # Not used for keyword matching
#                     match=models.MatchValue(value=value) # Exact match for keyword/string
#                 ))
#             query_filter = models.Filter(must=must_conditions)

#         search_result = self.client.search(
#             collection_name=self.collection_name,
#             query_vector=query_vector,
#             query_filter=query_filter,
#             limit=limit
#         )
        
#         results = []
#         for hit in search_result:
#             results.append({
#                 "id": hit.id,
#                 "score": hit.score,
#                 "payload": hit.payload
#             })
#         return results

# # Example Usage (for testing during development)
# if __name__ == "__main__":
#     # Configure Qdrant client
#     QDRANT_HOST = os.getenv("QDRANT_HOST", "localhost")
#     QDRANT_PORT = int(os.getenv("QDRANT_PORT", 6333)) # Default for local Qdrant
#     QDRANT_API_KEY = os.getenv("QDRANT_API_KEY") # Set for cloud Qdrant

#     qdrant_service = QdrantClientService(host=QDRANT_HOST, port=QDRANT_PORT, api_key=QDRANT_API_KEY)
    
#     # Recreate collection (be careful, this deletes existing data!)
#     qdrant_service.recreate_collection()

#     # Dummy data for insertion
#     dummy_points = [
#         {
#             "id": "doc1-en-chunk0",
#             "vector": [0.1] * 1536,  # Replace with actual embeddings
#             "payload": {
#                 "chunk_text": "This is a chunk about Physical AI in English.",
#                 "source_file": "01-physical-ai-intro/ch01-what-is-physical-ai.md",
#                 "chapter_title": "Physical AI & Embodied Intelligence",
#                 "section_title": "Defining Physical AI",
#                 "page_url": "/docs/physical-ai-intro",
#                 "locale": "en",
#                 "order_in_document": 0
#             }
#         },
#         {
#             "id": "doc1-ur-chunk0",
#             "vector": [0.2] * 1536, # Replace with actual embeddings
#             "payload": {
#                 "chunk_text": "Yeh Physical AI ke baray mein aik Roman Urdu chunk hai.",
#                 "source_file": "01-physical-ai-intro/ch01-what-is-physical-ai.md",
#                 "chapter_title": "Physical AI aur Mujassam Zehanat",
#                 "section_title": "Mujassam Zehanat ki Tareef",
#                 "page_url": "/docs/physical-ai-intro",
#                 "locale": "ur",
#                 "order_in_document": 0
#             }
#         },
#         {
#             "id": "doc2-en-chunk0",
#             "vector": [0.3] * 1536, # Replace with actual embeddings
#             "payload": {
#                 "chunk_text": "ROS 2 is the robotic nervous system in English.",
#                 "source_file": "ros2-middleware.md",
#                 "chapter_title": "ROS 2 – The Robotic Nervous System",
#                 "section_title": "What is ROS 2?",
#                 "page_url": "/docs/ros2-middleware",
#                 "locale": "en",
#                 "order_in_document": 0
#             }
#         }
#     ]

#     qdrant_service.insert_vectors(dummy_points)

#     # Dummy query vector for search
#     query_vec = [0.15] * 1536

#     print("\nSearching for English content:")
#     english_results = qdrant_service.search_vectors(query_vec, limit=2, filters={"locale": "en"})
#     for res in english_results:
#         print(f"  ID: {res['id']}, Score: {res['score']}, Text: {res['payload']['chunk_text'][:50]}...")

#     print("\nSearching for Urdu content:")
#     urdu_results = qdrant_service.search_vectors(query_vec, limit=1, filters={"locale": "ur"})
#     for res in urdu_results:
#         print(f"  ID: {res['id']}, Score: {res['score']}, Text: {res['payload']['chunk_text'][:50]}...")

#     print("\nSearching for all content related to Physical AI chapter:")
#     physical_ai_results = qdrant_service.search_vectors(query_vec, limit=2, filters={"chapter_title": "Physical AI & Embodied Intelligence"})
#     for res in physical_ai_results:
#         print(f"  ID: {res['id']}, Score: {res['score']}, Text: {res['payload']['chunk_text'][:50]}...")
