# models.py
from pydantic import BaseModel, ConfigDict
from datetime import datetime


class NoteCreate(BaseModel):
    title: str
    content: str
    is_pinned: bool = False


class Note(BaseModel):
    id: int
    title: str
    content: str
    is_pinned: bool
    created_at: datetime

    # This configuration tells Pydantic to read data from SQLAlchemy objects
    model_config = ConfigDict(from_attributes=True)
