
from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database.dependencies import get_db

from app.routes.topics import router as topics_router
from app.routes.research import router as research_router

app = FastAPI(
    title="RecallOS API",
    description="Backend API for RecallOS",
    version="0.1.0"
)

app.include_router(topics_router)
app.include_router(research_router)

@app.get("/")
def root():
    return {
        "message": "Welcome to RecallOS API"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.get("/health/database")
def database_health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))

    return {
        "status": "connected",
        "database": "SQLite"
    }
