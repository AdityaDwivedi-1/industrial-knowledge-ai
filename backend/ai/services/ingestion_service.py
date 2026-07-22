"""
End-to-End Document Ingestion Pipeline
"""

from pathlib import Path

from ai.chunking.chunker import DocumentChunker
from ai.embeddings.embedding_model import EmbeddingService
from ai.ocr.easyocr_engine import EasyOCREngine
from ai.parser.parser import DocumentParser
from ai.vectorstore.qdrant_client import QdrantService


class IngestionService:

    def __init__(self):

        self.parser = DocumentParser()
        self.ocr = EasyOCREngine()
        self.chunker = DocumentChunker()
        self.embedder = EmbeddingService()
        self.qdrant = QdrantService()

        self.qdrant.create_collection()

    def ingest(self, file_path: str | Path):

        file_path = Path(file_path)

        # --------------------------
        # Parse document
        # --------------------------

        document = self.parser.parse(file_path)

        # --------------------------
        # OCR for images
        # --------------------------

        if file_path.suffix.lower() in {".png", ".jpg", ".jpeg"}:

            document.pages[0].text = self.ocr.extract_text(file_path)

        # --------------------------
        # Chunk document
        # --------------------------

        chunks = self.chunker.chunk_document(document)

        # --------------------------
        # Generate embeddings
        # --------------------------

        texts = [chunk.text for chunk in chunks]

        vectors = self.embedder.embed_batch(texts)

        for chunk, vector in zip(chunks, vectors):
            chunk.embedding = vector

        # --------------------------
        # Store in Qdrant
        # --------------------------

        self.qdrant.add_chunks(chunks)

        return {
            "status": "success",
            "document_name": document.metadata.filename,
            "file_type": document.metadata.file_type,
            "pages": len(document.pages),
            "chunks": len(chunks),
            "collection": self.qdrant.COLLECTION_NAME,
        }