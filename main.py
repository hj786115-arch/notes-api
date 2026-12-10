from fastapi import FastAPI  # noqa: I001
from pydantic import BaseModel


app = FastAPI(title="Notes API")

# ---------in-memory Storage------
notes: dict[int, dict] = {}
next_id: int = 1

# ---------pydantic models---------


class NoteCreate(BaseModel):
    """Input model — what the client sends on POST/PUT."""

    title: str
    content: str
    is_pinned: bool = False


class Note(BaseModel):
    id: int
    title: str
    content: str
    is_pinned: bool


@app.get("/")
def root():
    return {"message": "Hello, FastAPI!"}


# ------path parameter-----
@app.get("/notes/{note_id}")
def get_note(note_id: int):
    return {"note_id": note_id}


@app.get("/notes")
def list_notes(search: str | None = None, limit: int = 10):
    return {"search": search, "limit": limit}
