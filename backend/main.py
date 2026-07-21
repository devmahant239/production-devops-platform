from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from prometheus_fastapi_instrumentator import Instrumentator

from app.database import (
    engine,
    SessionLocal
)

from app import models
from app.schemas import UserCreate


# Create database tables
models.Base.metadata.create_all(bind=engine)


# Create FastAPI application
app = FastAPI(
    title="Production DevOps Platform"
)


# Enable Prometheus Instrumentation
Instrumentator().instrument(app).expose(app)


# Database Dependency
def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# Home Endpoint
@app.get("/")
def home():

    return {
        "message": "DevOps Platform API Running - Version 4"
    }


# Health Check
@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


# Create User
@app.post("/users")
def create_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    new_user = models.User(
        name=user.name,
        email=user.email
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user