# main.py
from fastapi import FastAPI
from routers import notes
from database import engine
import db_models  # <--- Zaroori hai taake SQLAlchemy ko table ka pata chale

app = FastAPI(title="Notes API")

# Yeh line database mein table create karti hai
db_models.Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"message": "Hello, FastAPI!"}


app.include_router(notes.router)
