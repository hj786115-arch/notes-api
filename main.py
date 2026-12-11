from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from datetime import datetime, timezone
import threading

lock = threading.Lock()

app = FastAPI(title="Notes API")

notes: dict[int, dict] = {}
next_id: int = 1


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


def get_note_or_404(note_id: int) -> dict:
    if note_id not in notes:
        raise HTTPException(status_code=404, detail="Note not found")
    return notes[note_id]


@app.get("/")
def root():
    return {"message": "Hello, FastAPI!"}


@app.get("/notes", response_model=list[Note])
def list_notes(search: str | None = None):
    result = list(notes.values())

    if search:
        s = search.lower()
        result = [
            n for n in result if s in n["title"].lower() or s in n["content"].lower()
        ]

    return result


@app.get("/notes/{note_id}", response_model=Note)
def get_note(note: dict = Depends(get_note_or_404)):
    return note


@app.post("/notes", response_model=Note, status_code=201)
def create_note(note: NoteCreate):
    global next_id
    with lock:
        new_note = {
            "id": next_id,
            "title": note.title,
            "content": note.content,
            "is_pinned": note.is_pinned,
            "created_at": datetime.now(timezone.utc),
        }
        notes[next_id] = new_note
        next_id += 1
    return new_note


@app.put("/notes/{note_id}", response_model=Note)
def replace_note(note: NoteCreate, existing: dict = Depends(get_note_or_404)):
    updated = {
        "id": existing["id"],
        "title": note.title,
        "content": note.content,
        "is_pinned": note.is_pinned,
        "created_at": existing["created_at"],
    }
    notes[existing["id"]] = updated
    return updated


@app.patch("/notes/{note_id}/pin", response_model=Note)
def toggle_pin(existing: dict = Depends(get_note_or_404)):
    existing["is_pinned"] = not existing["is_pinned"]
    return existing


@app.delete("/notes/{note_id}", status_code=204)
def delete_note(existing: dict = Depends(get_note_or_404)):
    del notes[existing["id"]]
    return None
