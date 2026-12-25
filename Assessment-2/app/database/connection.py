from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL = "sqlite:///./inventory.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# creates database sessions
SessionLocal = sessionmaker(
    bind=engine,
    autoflush = False,
    autocommit= False
)

# parent class of ORM models
class Base(DeclarativeBase):
    pass

# provides and closes database sessions for each request
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
