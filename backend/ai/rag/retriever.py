from ai.embeddings.embedding_model import EmbeddingService
from ai.vectorstore.qdrant_client import QdrantService
from ai.rag.filters import MetadataFilter


class Retriever:

    def __init__(self):
        self.embedder = EmbeddingService()
        self.qdrant = QdrantService()

    def retrieve(
        self,
        question: str,
        limit: int = 5,
        document_name: str | None = None,
        page_number: int | None = None,
    ):

        metadata_filter = MetadataFilter.build(
            document_name=document_name,
            page_number=page_number,
        )

        query_vector = self.embedder.embed_text(question)

        results = self.qdrant.client.query_points(
            collection_name=self.qdrant.COLLECTION_NAME,
            query=query_vector,
            query_filter=metadata_filter,
            limit=limit,
        )

        return [
            {
                "score": point.score,
                "text": point.payload["text"],
                "page": point.payload["page"],
                "document": point.payload["document"],
            }
            for point in results.points
        ]