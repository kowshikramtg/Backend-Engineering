from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.note import Note
from app.schemas.note import NoteCreate, NoteUpdate


# creating new notes 
def create_note(
        db: Session,
        user_id: int,
        note_data: NoteCreate       
) -> Note:
    new_note = Note(
        title=note_data.title,
        content=note_data.content,
        user_id=user_id
    ) 
    db.add(new_note)
    db.commit()
    db.refresh(new_note)
    return new_note

# returining notes form their authorized users 
def get_user_notes(db: Session, user_id: int) -> list[Note]:
    return list(
        db.scalars(
            select(Note).where(Note.user_id==user_id)
        ).all()
    )


# updating notes info form authorized users 
def update_user_note(
        db: Session,
        note_id: int,
        user_id: int,
        note_data: NoteUpdate
) -> Note | None:

    note  = db.scalar(
        select(Note).where(
            Note.id == note_id,
            Note.user_id == user_id
        )
    )
    if note is None:
        return None

    updates = note_data.model_dump(exclude_unset=True)


    for field, value in updates.items():
        if value is not None:
            setattr(note, field, value)

    db.commit()
    db.refresh(note)

    return note


# deleteing notes from users 
def delete_user_note(
        db: Session,
        note_id: int,
        user_id: int
) -> bool:
    note =  db.scalar(
        select(Note).where(
            Note.id == note_id,
            Note.user_id == user_id
        )
    )

    if note is None:
        return False
    db.delete(note)
    db.commit()

    return True