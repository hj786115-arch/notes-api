# routers/notes.py
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from models import Note, NoteCreate
from db_models import NoteDB
from database import get_db

router = APIRouter()


# Dependency: Check whether the note exists or return 404
def get_note_or_404(note_id: int, db: Session = Depends(get_db)) -> NoteDB:
    note = db.query(NoteDB).filter(NoteDB.id == note_id).first()
    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@router.get("/notes", response_model=list[Note])
def list_notes(search: str | None = None, db: Session = Depends(get_db)):
    query = db.query(NoteDB)
    if search:
        search_format = f"%{search.lower()}%"
        # Search the database with a case-insensitive ilike operation
        query = query.filter(
            (NoteDB.title.ilike(search_format)) | (NoteDB.content.ilike(search_format))
        )
    return query.all()


@router.get("/notes/{note_id}", response_model=Note)
def get_note(note: NoteDB = Depends(get_note_or_404)):
    return note


@router.post("/notes", response_model=Note, status_code=201)
def create_note(note: NoteCreate, db: Session = Depends(get_db)):
    # Create a new database object
    new_note = NoteDB(title=note.title, content=note.content, is_pinned=note.is_pinned)
    db.add(new_note)  # Add it to the database
    db.commit()  # Save it permanently
    db.refresh(new_note)  # Retrieve the ID and timestamp
    return new_note


@router.put("/notes/{note_id}", response_model=Note)
def replace_note(
    note: NoteCreate,
    existing: NoteDB = Depends(get_note_or_404),
    db: Session = Depends(get_db),
):
    existing.title = note.title
    existing.content = note.content
    existing.is_pinned = note.is_pinned
    db.commit()
    db.refresh(existing)
    return existing


@router.patch("/notes/{note_id}/pin", response_model=Note)
def toggle_pin(
    existing: NoteDB = Depends(get_note_or_404), db: Session = Depends(get_db)
):
    existing.is_pinned = not existing.is_pinned
    db.commit()
    db.refresh(existing)
    return existing


@router.delete("/notes/{note_id}", status_code=204)
def delete_note(
    existing: NoteDB = Depends(get_note_or_404), db: Session = Depends(get_db)
):
    db.delete(existing)
    db.commit()
    return None
