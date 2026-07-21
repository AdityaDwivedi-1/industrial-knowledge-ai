from fastapi import FastAPI

from app.routes.document import router as document_router
from app.routes.chat import router as chat_router
from app.routes.graph import router as graph_router

app = FastAPI(
    title="Industrial Knowledge AI Backend",
    version="1.0.0"
)

app.include_router(document_router)
app.include_router(chat_router)
app.include_router(graph_router)

@app.get("/")
def root():
    return {
        "message": "Industrial Knowledge AI Backend is running"
    }