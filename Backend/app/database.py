from sqlmodel import SQLModel, Session, create_engine

DATABASE_URL = "sqlite:///app.db"
engine = create_engine(DATABASE_URL, echo=True)

def init_db():
    SQLModel.metadata.create_all(engine)

def get_db():
    with Session(engine) as session:
        yield session
