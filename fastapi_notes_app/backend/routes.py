from fastapi import APIRouter, Depends, HTTPException
from .import schemas, crud
from sqlalchemy.orm import Session
from .database import get_db

router = APIRouter(prefix="/notes", tags=["notes"])

@router.post("", response_model=schemas.NoteOut)
def create_note(note: schemas.NoteCreate, db: Session=Depends(get_db)):
    return crud.create_note(db, note)

@router.get("", response_model=list[schemas.NoteOut])
def get_notes(db: Session=Depends(get_db)):
    return crud.get_notes(db)

@router.delete("/{note_id}")
def delete_note(note_id: int, db: Session=Depends(get_db)):
    ok = crud.delete_note(db, note_id)
    if not ok: 
        raise HTTPException(status_code=404, detail="Note not found")
    return {"ok": True}