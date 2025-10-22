# app/routers/supervisor_ui.py
from fastapi import APIRouter, Depends
from sqlmodel import Session
from app.database import get_db

router = APIRouter(prefix="/supervisor", tags=["supervisor"])

@router.get("/pending")
def get_pending_requests(session: Session = Depends(get_db)):
    from app.models import HelpRequest  # local import
    return session.query(HelpRequest).filter(HelpRequest.status == "pending").all()
