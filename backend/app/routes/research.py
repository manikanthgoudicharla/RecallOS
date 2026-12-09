
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.schemas.research_item import (
    ResearchItemCreate,
    ResearchItemRead
)
from app.services.research_service import create_research_item


router = APIRouter(
    prefix="/research",
    tags=["Research"]
)


@router.post(
    "/",
    response_model=ResearchItemRead,
    status_code=status.HTTP_201_CREATED
)
def create_research_endpoint(
    research_data: ResearchItemCreate,
    db: Session = Depends(get_db)
):
    try:
        return create_research_item(db, research_data)

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        ) from error
