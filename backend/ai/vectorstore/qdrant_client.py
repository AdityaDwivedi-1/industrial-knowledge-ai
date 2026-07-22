"""
Qdrant Vector Store Client for INDUS MIND
"""

from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    VectorParams,
    PointStruct,
)


class QdrantService:

    COLLECTION_NAME = "industrial_documents"

    VECTOR_SIZE = 384

    def __init__(
        self,
        host: str = "localhost",
        port: int = 6333,
    ):

        self.client = QdrantClient(
            host=host,
            port=port,
        )

    def recreate_collection(self):
        self.client.recreate_collection(
            collection_name=self.COLLECTION_NAME,
            vectors_config=VectorParams(
                size=self.VECTOR_SIZE,
                distance=Distance.COSINE,
            ),
        )

    def create_collection(self):

        collections = self.client.get_collections().collections

        existing = [c.name for c in collections]

        if self.COLLECTION_NAME in existing:
            return

        self.client.create_collection(

            collection_name=self.COLLECTION_NAME,

            vectors_config=VectorParams(

                size=self.VECTOR_SIZE,

                distance=Distance.COSINE,

            ),
        )

    def add_chunks(
        self,
        chunks,
    ):

        points = []

        for chunk in chunks:

            points.append(

                PointStruct(

                    id=chunk.chunk_id,

                    vector=chunk.embedding,

                    payload={

                        "document": chunk.document_name,

                        "page": chunk.page_number,

                        "text": chunk.text,

                        **chunk.metadata,

                    },

                )
            )

        self.client.upsert(

            collection_name=self.COLLECTION_NAME,

            points=points,

        )