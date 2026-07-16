from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session


from app.database import (
    engine,
    SessionLocal
)

from app import models
from app.schemas import UserCreate


models.Base.metadata.create_all(
    bind=engine
)


app = FastAPI(
    title="Production DevOps Platform"
)


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()



@app.get("/")
def home():

    return {
        "message":
        "DevOps Platform API Running - Version 3"
    }



@app.get("/health")
def health():

    return {
        "status":
        "healthy"
    }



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