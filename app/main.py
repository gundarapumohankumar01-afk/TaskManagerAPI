
from fastapi import FastAPI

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
