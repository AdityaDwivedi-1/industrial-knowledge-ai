"""
Common document schemas used across the AI pipeline.

Every parser returns a ParsedDocument.
Every chunker returns a list of DocumentChunk.
"""

from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class DocumentPage(BaseModel):
    """Represents a single page/sheet/image extracted from a document."""

    page_number: int = Field(..., description="Page or sheet number")
    text: str = Field(..., description="Extracted text from this page")


class DocumentMetadata(BaseModel):
    """Metadata associated with the original uploaded document."""

    filename: str
    file_type: str
    file_size: int

    created_at: datetime | None = None
    modified_at: datetime | None = None

    author: str | None = None
    title: str | None = None
    subject: str | None = None

    additional_metadata: dict[str, Any] = Field(default_factory=dict)


class ParsedDocument(BaseModel):
    """Standard output produced by every parser."""

    metadata: DocumentMetadata
    pages: list[DocumentPage]


class DocumentChunk(BaseModel):
    """Represents a semantic chunk ready for embedding."""

    chunk_id: str

    document_name: str

    page_number: int

    text: str

    embedding: list[float] | None = None

    section: str | None = None

    metadata: dict[str, Any] = Field(default_factory=dict)
