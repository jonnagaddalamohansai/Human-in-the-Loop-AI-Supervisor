from sqlmodel import SQLModel, create_engine, Session
from typing import Generator

DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(DATABASE_URL, echo=True)

def init_db():
    from app.models import HelpRequest
    SQLModel.metadata.create_all(engine)

def get_db() -> Generator:
    with Session(engine) as session:
        yield session
