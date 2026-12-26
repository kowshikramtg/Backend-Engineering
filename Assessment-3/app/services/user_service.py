from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.security import hash_password
from app.models.user import User, UserRole
from app.schemas.user import UserCreate



def register_user(db: Session, user_data: UserCreate) -> User:
    new_user = User(
        name = user_data.name,
        email = user_data.email.strip().lower(),
        hashed_password=hash_password(user_data.password),
        role=UserRole.USER
    )

    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
    except IntegrityError:
        db.rollback()
        raise ValueError("Email already registered")