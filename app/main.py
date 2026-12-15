
from fastapi import FastAPI
from .database import engine, Base
from . import models

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to Task Manager API"}

@app.get("/health")
def health_check():
    return {"status": "API is running"}

@app.get("/about")
def about():
    return {
        "project": "Task Manager API",
        "technology": "FastAPI",
        "database": "SQLite"
    }
