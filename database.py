# database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# Yeh hamara database URL hai (SQLite file use kar rahe hain)
DATABASE_URL = "sqlite:///./notes.db"

# Engine database se connection banata hai
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# SessionLocal har request ke liye ek naya session (conversation) banayega
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# Base class jisse hum apne Database Models banayenge
class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
