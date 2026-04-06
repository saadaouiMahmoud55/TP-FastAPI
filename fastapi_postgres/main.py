from fastapi import FastAPI
from .database import SessionLocal, engine
from .models import Base, User

app = FastAPI()

@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

@app.get("/")
def read_root():
    return {"message": "Hello FastAPI"}

@app.post("/users/")
def create_user(name: str, email: str):
    db = SessionLocal()
    try:
        user = User(name=name, email=email)
        db.add(user)
        db.commit()
        db.refresh(user)
        return {"message": "User created", "user_id": user.id}
    finally:
        db.close()

@app.get("/users/")
def get_users():
    db = SessionLocal()
    try:
        return db.query(User).all()
    finally:
        db.close()
