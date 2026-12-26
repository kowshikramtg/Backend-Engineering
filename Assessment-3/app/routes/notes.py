from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user
from app.database.connection import get_db
from app.models.user import User
from app.schemas.note import NoteCreate, NoteResponse, NoteUpdate
from app.services.note_service import (
    create_note,
    delete_user_note,
    get_user_notes,
    update_user_note,
)

router = APIRouter(prefix="/notes", tags=["Notes"])

# creating new notes route 
@router.post(
    "",
    response_model=NoteResponse,
    status_code=status.HTTP_201_CREATED
)
def create(
    note_data: NoteCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return create_note(db, current_user.id, note_data)


# retriveing notes from users route 
@router.get("", response_model=list[NoteResponse])
def get_all(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_user_notes(db, current_user.id)


# updating notes router
@router.patch("/{note_id}", response_model=NoteResponse)
def update(
    note_id: int,
    note_data: NoteUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    note = update_user_note(
        db, note_id, current_user.id, note_data
    )

    if note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    return note


# deleting notes route 
@router.delete(
    "/{note_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete(
    note_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    deleted = delete_user_note(db, note_id, current_user.id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

