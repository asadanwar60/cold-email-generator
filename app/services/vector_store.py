from qdrant_client import QdrantClient
from langchain_qdrant import QdrantVectorStore

from app.services.embeddings import embedding_model


client = QdrantClient(
    url="http://localhost:6333"
)

vectorstore = QdrantVectorStore(
    client=client,
    collection_name="documents",
    embedding=embedding_model,
     content_payload_key="text",
)