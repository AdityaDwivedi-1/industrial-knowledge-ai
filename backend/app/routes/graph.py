from fastapi import APIRouter
from pydantic import BaseModel

from app.services.graph_service import create_entities_and_relationships

router = APIRouter(
    prefix="/graph",
    tags=["Knowledge Graph"]
)


class GraphRequest(BaseModel):
    entities: list
    relationships: list


@router.post("/build")
def build_graph(request: GraphRequest):

    result = create_entities_and_relationships(
        {
            "entities": request.entities,
            "relationships": request.relationships
        }
    )

    return result