# database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# This is our database URL (using a SQLite file)
DATABASE_URL = "sqlite:///./notes.db"

# The engine creates a connection to the database
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# SessionLocal creates a new session for each request
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# Base class used to create our database models
class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
