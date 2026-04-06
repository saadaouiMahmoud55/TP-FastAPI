import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = os.environ.get(
    "DATABASE_URL",
    "postgresql://postgres:SaaMah@127.0.0.1:5432/tp_fastapi",
)

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)