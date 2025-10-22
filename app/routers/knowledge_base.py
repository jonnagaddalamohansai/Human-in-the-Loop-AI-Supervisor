from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.database import get_db
from app.models import HelpRequest
from app.routers import knowledge_base


from pydantic import BaseModel

router = APIRouter(prefix="/knowledge", tags=["knowledge"])

class KBCreate(BaseModel):
    question: str
    answer: str

@router.get("/")
def list_kb(session: Session = Depends(get_db)):
    statement = select(Knowledge_base).order_by(Knowledge_base.created_at.desc())
    return session.exec(statement).all()

@router.post("/")
def create_kb(payload: KBCreate, session: Session = Depends(get_db)):
    kb = Knowledge_base(question=payload.question, answer=payload.answer, source="manual")
    session.add(kb)
    session.commit()
    session.refresh(kb)
    return kb
