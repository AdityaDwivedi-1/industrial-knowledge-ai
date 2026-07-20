from fastapi import APIRouter, UploadFile, File
import os
import shutil

from app.services.pdf_service import extract_text
from app.services.chunk_service import chunk_text
from app.services.metadata_service import create_metadata

router = APIRouter(prefix="/documents", tags=["Documents"])

UPLOAD_DIR = "data/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    filepath = os.path.join(UPLOAD_DIR, file.filename)

    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Step 1: Extract text
    text = extract_text(filepath)

    # Step 2: Chunk text
    chunks = chunk_text(text)

    # Step 3: Generate metadata
    metadata = create_metadata(file.filename, chunks)

    return {
        "filename": file.filename,
        "status": "processed",
        "total_chunks": len(chunks),
        "metadata": metadata
    }