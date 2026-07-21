from fastapi import APIRouter
from pydantic import BaseModel

from app.services.rag_service import generate_answer

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


class QuestionRequest(BaseModel):
    question: str


@router.post("/ask")
def ask_ai(request: QuestionRequest):

    answer = generate_answer(request.question)

    return {
        "question": request.question,
        "answer": answer
    }