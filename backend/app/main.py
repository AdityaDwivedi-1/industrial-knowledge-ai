from fastapi import FastAPI

from app.routes.document import router as document_router

app = FastAPI(
    title="Industrial Knowledge AI Backend",
    version="1.0.0"
)

app.include_router(document_router)


@app.get("/")
def root():
    return {
        "message": "Industrial Knowledge AI Backend is running"
    }