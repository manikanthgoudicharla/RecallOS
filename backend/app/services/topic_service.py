
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.topic import Topic
from app.schemas.topic import TopicCreate, TopicRead, TopicUpdate
from fastapi import HTTPException


def create_topic(db: Session, topic_data: TopicCreate) -> Topic:
    existing_topic = db.scalar(
        select(Topic).where(Topic.name == topic_data.name)
    )

    if existing_topic:
        raise ValueError("A topic with this name already exists.")

    new_topic = Topic(
        name=topic_data.name,
        description=topic_data.description
    )

    db.add(new_topic)
    db.commit()
    db.refresh(new_topic)

    return new_topic


def get_all_topics(db: Session) -> list[Topic]:
    statement = select(Topic).order_by(Topic.created_at.desc())

    topics = db.scalars(statement).all()

    return list(topics)


def get_topic_by_id(db: Session, topic_id: int) -> Topic:
    topic = db.get(Topic, topic_id)

    if topic is None:
        raise ValueError("Topic not found.")

    return topic


def update_topic(
    db: Session,
    topic_id: int,
    topic_data: TopicUpdate
) -> Topic:
    topic = db.get(Topic, topic_id)

    if topic is None:
        raise ValueError("Topic not found.")

    updates = topic_data.model_dump(exclude_unset=True)

    if "name" in updates:
        if updates["name"] is None:
            raise ValueError("Topic name cannot be empty.")

        existing_topic = db.scalar(
            select(Topic).where(
                Topic.name == updates["name"],
                Topic.id != topic_id
            )
        )

        if existing_topic:
            raise ValueError("A topic with this name already exists.")

    for field, value in updates.items():
        setattr(topic, field, value)

    db.commit()
    db.refresh(topic)

    return 


def delete_topic(db: Session, topic_id: int) -> None:
    topic = db.get(Topic, topic_id)

    if topic is None:
        raise ValueError("Topic not found.")

    if topic.research_items:
        raise ValueError(
            "Cannot delete a topic containing research items."
        )

    db.delete(topic)
    db.commit()








