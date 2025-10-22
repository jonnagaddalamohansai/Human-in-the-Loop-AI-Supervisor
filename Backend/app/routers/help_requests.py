from fastapi import APIRouter, Depends
from sqlmodel import select, Session
from app.database import get_db
from app.models import HelpRequest

router = APIRouter(tags=["help"])

@router.get("/pending")
def get_pending_requests(session: Session = Depends(get_db)):
    requests = session.exec(select(HelpRequest).where(HelpRequest.status == "pending")).all()
    return requests
