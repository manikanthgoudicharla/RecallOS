
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ResearchItemCreate(BaseModel):
    topic_id: int
    title: str = Field(min_length=1, max_length=300)
    source_url: str | None = None
    selected_text: str | None = None
    notes: str | None = None


class ResearchItemUpdate(BaseModel):
    topic_id: int | None = None
    title: str | None = Field(
        default=None,
        min_length=1,
        max_length=300
    )
    source_url: str | None = None
    selected_text: str | None = None
    notes: str | None = None


class ResearchItemRead(BaseModel):
    id: int
    topic_id: int
    title: str
    source_url: str | None
    selected_text: str | None
    notes: str | None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
