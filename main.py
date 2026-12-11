# main.py
from fastapi import FastAPI
from routers import notes
from database import engine
import db_models  # Required so SQLAlchemy knows the table

app = FastAPI(title="Notes API")

# This line creates the tables in the database
db_models.Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"message": "Hello, FastAPI!"}


app.include_router(notes.router)
