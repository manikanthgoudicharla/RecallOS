
from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime


class TopicCreate(BaseModel):
    name: str = Field(min_length=1, max_length=150)
    description: str | None = None


class TopicUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=150)
    description: str | None = None


class TopicRead(BaseModel):
    id: int
    name: str
    description: str | None
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)
