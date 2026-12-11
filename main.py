# main.py
from fastapi import FastAPI
from routers import notes  # Import the notes router

app = FastAPI(title="Notes API")


# Health check
@app.get("/")
def root():
    return {"message": "Hello, FastAPI!"}


# Include all notes endpoints in the app
app.include_router(notes.router)
