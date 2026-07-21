from fastapi import FastAPI, Depends
from fastapi.responses import Response
from sqlalchemy.orm import Session

from prometheus_client import (
    generate_latest,
    CONTENT_TYPE_LATEST,
    REGISTRY
)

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
        "message": "DevOps Platform API Running - Version 3"
    }


# Health Check Endpoint
@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


# Prometheus Metrics Endpoint
@app.get("/metrics")
def metrics():

    return Response(
        content=generate_latest(REGISTRY),
        media_type=CONTENT_TYPE_LATEST
    )


# Create User Endpoint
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