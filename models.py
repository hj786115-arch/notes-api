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

    # Yeh line Pydantic ko batati hai ke data SQLAlchemy object se aayega
    model_config = ConfigDict(from_attributes=True)
