# app/routers/supervisor_ui.py
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.database import init_db, get_db
from app.models import HelpRequest
from app.routers import knowledge_base


router = APIRouter(prefix="/supervisor", tags=["supervisor"])

@router.get("/pending")
def get_pending_requests(db: Session = Depends(get_db)):
    statement = select(HelpRequest).where(HelpRequest.status == "pending").order_by(HelpRequest.created_at.desc())
    pending_requests = db.exec(statement).all()
    return pending_requests

@router.post("/resolve/{request_id}")
def resolve_request(request_id: int, answer: str, db: Session = Depends(get_db)):
    help_request = db.get(HelpRequest, request_id)
    if not help_request:
        raise HTTPException(status_code=404, detail="Request not found")

    help_request.answer = answer
    help_request.status = "resolved"
    db.add(help_request)
    db.commit()
    db.refresh(help_request)

    # simulate notifying the customer
    print(f"[TO CUSTOMER] ({help_request.customer_name}): {answer}")
    return {"message": "Request resolved", "request_id": request_id, "answer": answer}

@router.get("/history")
def get_all_requests(db: Session = Depends(get_db)):
    statement = select(HelpRequest).order_by(HelpRequest.created_at.desc())
    all_requests = db.exec(statement).all()
    return all_requests
