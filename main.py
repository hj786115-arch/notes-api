from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime, timezone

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


@app.get("/")
def root():
    return {"message": "Hello, FastAPI!"}


@app.get("/notes/{note_id}")
def get_note(note_id: int):
    if note_id not in notes:
        raise HTTPException(status_code=404, detail="Note not found")
    return notes[note_id]


@app.get("/notes", response_model=list[Note])
def list_notes(search: str | None = None):
    result = list(notes.values())

    if search:
        s = search.lower()
        result = [
            n for n in result if s in n["title"].lower() or s in n["content"].lower()
        ]

    return result


# Step 5 — REAL POST (replaced temporary)
@app.post("/notes", response_model=Note, status_code=201)
def create_note(note: NoteCreate):
    global next_id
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
def replace_note(note_id: int, note: NoteCreate):
    if note_id not in notes:
        raise HTTPException(status_code=404, detail="Note not found")
    updated = {
        "id": note_id,
        "title": note.title,
        "content": note.content,
        "is_pinned": note.is_pinned,
        "created_at": notes[note_id]["created_at"],
    }
    notes[note_id] = updated
    return updated


@app.delete("/notes/{note_id}", status_code=204)
def delete_note(note_id: int):
    if note_id not in notes:
        raise HTTPException(status_code=404, detail="Note not found")
    del notes[note_id]
    return None
