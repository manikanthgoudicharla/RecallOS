
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.schemas.topic import TopicCreate, TopicRead, TopicUpdate

from app.services.topic_service import (
    create_topic,
    get_all_topics,
    get_topic_by_id,
    update_topic,
    delete_topic
)


router = APIRouter(
    prefix="/topics",
    tags=["Topics"]
)


@router.post(
    "/",
    response_model=TopicRead,
    status_code=status.HTTP_201_CREATED
)
def create_topic_endpoint(
    topic_data: TopicCreate,
    db: Session = Depends(get_db)
):
    try:
        return create_topic(db, topic_data)

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        ) from error


@router.get(
    "/",
    response_model=list[TopicRead]
)
def get_topics_endpoint(
    db: Session = Depends(get_db)
):
    return get_all_topics(db)


@router.get(
    "/{topic_id}",
    response_model=TopicRead
)
def get_topic_endpoint(
    topic_id: int,
    db: Session = Depends(get_db)
):
    try:
        return get_topic_by_id(db, topic_id)

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        ) from error


@router.patch(
    "/{topic_id}",
    response_model=TopicRead
)
def update_topic_endpoint(
    topic_id: int,
    topic_data: TopicUpdate,
    db: Session = Depends(get_db)
):
    try:
        return update_topic(db, topic_id, topic_data)

    except ValueError as error:
        message = str(error)

        error_status = (
            status.HTTP_404_NOT_FOUND
            if message == "Topic not found."
            else status.HTTP_409_CONFLICT
        )

        raise HTTPException(
            status_code=error_status,
            detail=message
        ) from error


@router.delete(
    "/{topic_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_topic_endpoint(
    topic_id: int,
    db: Session = Depends(get_db)
):
    try:
        delete_topic(db, topic_id)

    except ValueError as error:
        message = str(error)

        error_status = (
            status.HTTP_404_NOT_FOUND
            if message == "Topic not found."
            else status.HTTP_409_CONFLICT
        )

        raise HTTPException(
            status_code=error_status,
            detail=message
        ) from error
