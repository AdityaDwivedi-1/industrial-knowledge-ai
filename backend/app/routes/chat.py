from fastapi import APIRouter
from pydantic import BaseModel

from app.services.search_service import search_documents

router = APIRouter(prefix="/chat", tags=["Chat"])


class QueryRequest(BaseModel):
    query: str


@router.post("/search")
def search(request: QueryRequest):
    results = search_documents(request.query)

    return {
        "query": request.query,
        "results": results
    }