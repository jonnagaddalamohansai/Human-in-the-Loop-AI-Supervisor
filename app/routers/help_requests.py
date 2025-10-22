# app/routers/help_requests.py
from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from app.models import HelpRequest
from app.database import get_db

router = APIRouter()

@router.get("/pending")
def get_pending_requests(session: Session = Depends(get_db)):
    requests = session.exec(select(HelpRequest).where(HelpRequest.status == "pending")).all()
    return requests
