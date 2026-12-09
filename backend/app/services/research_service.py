
from sqlalchemy.orm import Session

from app.models.topic import Topic
from app.models.research_item import ResearchItem
from app.schemas.research_item import ResearchItemCreate


def create_research_item(
    db: Session,
    research_data: ResearchItemCreate
) -> ResearchItem:

    topic = db.get(Topic, research_data.topic_id)

    if topic is None:
        raise ValueError("Topic not found.")

    new_research_item = ResearchItem(
        topic_id=research_data.topic_id,
        title=research_data.title,
        source_url=research_data.source_url,
        selected_text=research_data.selected_text,
        notes=research_data.notes
    )

    db.add(new_research_item)
    db.commit()
    db.refresh(new_research_item)

    return new_research_item
