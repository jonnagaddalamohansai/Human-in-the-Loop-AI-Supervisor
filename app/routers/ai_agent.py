from fastapi import APIRouter, BackgroundTasks, Depends
from sqlmodel import Session, select
from app.database import get_db
from app.models import HelpRequest

router = APIRouter(prefix="/ai", tags=["ai"])

HELP_REQUEST_TIMEOUT_SECONDS = 60 * 10  # 10 minutes

@router.post("/ask")
def ai_handle_question(customer_name: str, question: str, background_tasks: BackgroundTasks, session: Session = Depends(get_db)):
    # Check if question already exists
    req = session.exec(select(HelpRequest).where(HelpRequest.question == question)).first()
    if req:
        return {"status": "answered", "answer": req.answer or "Pending answer"}

    # Create new help request
    help_req = HelpRequest(customer_name=customer_name, question=question)
    session.add(help_req)
    session.commit()
    session.refresh(help_req)

    # Background task for timeout (optional)
    background_tasks.add_task(_watch_timeout, help_req.id, session)

    return {"status": "escalated", "request_id": help_req.id}


def _watch_timeout(request_id: int, session: Session):
    import time
    time.sleep(HELP_REQUEST_TIMEOUT_SECONDS)
    req = session.get(HelpRequest, request_id)
    if req and req.status == "pending":
        req.status = "unresolved"
        session.add(req)
        session.commit()
        print(f"[TIMEOUT] HelpRequest {request_id} marked unresolved after timeout.")
