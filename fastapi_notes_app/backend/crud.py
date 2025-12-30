from .import models, schemas

def create_note(db, note_create: schemas.NoteCreate):
    note = models.Note(content=note_create.content)
    db.add(note)
    db.commit()
    db.refresh(note)
    return note

def get_notes(db):
    return db.query(models.Note).order_by(models.Note.created_at.desc()).all()

def get_note(db, note_id: int):
    return db.query(models.Note).filter(models.Note.id == note_id).first()

def delete_note(db, note_id: int):
    note = get_note(db, note_id)
    if note is None:
        return False
    db.delete(note)
    db.commit()
    return True