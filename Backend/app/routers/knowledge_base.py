# app/routers/knowledge_base.py
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.database import init_db, get_db

from app.models import HelpRequest
from app.routers import knowledge_base


from pydantic import BaseModel

router = APIRouter(prefix="/kb", tags=["knowledge_base"])

class KBCreate(BaseModel):
    question: str
    answer: str

@router.get("/")
def list_kb(session: Session = Depends(get_db)):
    statement = select(Knowledge_base).order_by(Knowledge_base.created_at.desc())
    kb_entries = session.exec(statement).all()
    return {"total": len(kb_entries), "data": kb_entries}

@router.post("/")
def create_kb(payload: KBCreate, session: Session = Depends(get_db)):
    # Optional: check if question already exists
    existing = session.exec(select(Knowledge_base).where(Knowledge_base.question == payload.question)).first()
    if existing:
        raise HTTPException(status_code=400, detail="Question already exists in KB")

    kb = Knowledge_base(question=payload.question, answer=payload.answer, source="manual")
    session.add(kb)
    session.commit()
    session.refresh(kb)
    return {"message": "Knowledge added", "data": kb}
