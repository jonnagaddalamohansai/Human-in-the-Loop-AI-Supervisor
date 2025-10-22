from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from ..database import get_session
from ..models import HelpRequest, KnowledgeBase
from ..schemas import SupervisorAnswer
from ..utils.notifier import notify_customer_simulated
from datetime import datetime

router = APIRouter(prefix="/supervisor", tags=["supervisor"])

@router.post("/respond/{request_id}")
def respond(request_id: str, payload: SupervisorAnswer, session: Session = Depends(get_session)):
    req = session.get(HelpRequest, request_id)
    if not req:
        raise HTTPException(status_code=404, detail="Request not found")
    if req.status != "pending":
        raise HTTPException(status_code=400, detail="Request not pending")

    # 1) save supervisor answer & mark resolved
    req.supervisor_answer = payload.answer
    req.status = "resolved"
    req.resolved_at = datetime.utcnow()
    session.add(req)

    # 2) upsert into knowledge base (simple approach)
    kb = KnowledgeBase(question=req.question, answer=payload.answer, source="supervisor")
    session.add(kb)

    session.commit()
    session.refresh(req)

    # 3) notify customer immediately (simulated)
    notify_customer_simulated(req.customer_name, payload.answer)

    return {"status": "ok", "request": req}
