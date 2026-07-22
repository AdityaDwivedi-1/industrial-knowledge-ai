"""
Semantic document chunker for INDUS MIND.

Converts ParsedDocument into DocumentChunks.
"""

import uuid

import hashlib

from langchain_text_splitters import RecursiveCharacterTextSplitter

from ai.schemas.document import ParsedDocument, DocumentChunk


class DocumentChunker:

    def __init__(
        self,
        chunk_size: int = 500,
        chunk_overlap: int = 100,
    ):

        self.splitter = RecursiveCharacterTextSplitter(

            chunk_size=chunk_size,

            chunk_overlap=chunk_overlap,

            separators=[
                "\n\n",
                "\n",
                ". ",
                " ",
                "",
            ],
        )

    def chunk_document(
        self,
        document: ParsedDocument,
    ) -> list[DocumentChunk]:

        chunks = []

        for page in document.pages:

            if not page.text.strip():
                continue

            texts = self.splitter.split_text(page.text)

            for text in texts:

                chunks.append(

                    DocumentChunk(

                        chunk_id = hashlib.sha256(
                            (
                                document.metadata.filename
                                + str(page.page_number)
                                + text
                            ).encode()
                        ).hexdigest(),

                        document_name=document.metadata.filename,

                        page_number=page.page_number,

                        text=text,

                        metadata={
                            "file_type": document.metadata.file_type,
                            "source": document.metadata.filename,
                        },
                    )
                )

        return chunks