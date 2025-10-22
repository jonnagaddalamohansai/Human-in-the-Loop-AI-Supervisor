# app/routers/ai_agent.py

from fastapi import APIRouter, Depends, BackgroundTasks
from sqlmodel import Session
from app.schemas import AIAgentAsk
from app.database import get_db
from app.utils import ai_logic
from app.utils.notifier import notify_customer_simulated, notify_supervisor_simulated
from app.models import HelpRequest

import asyncio

router = APIRouter(prefix="/ai", tags=["ai"])

HELP_REQUEST_TIMEOUT_SECONDS = 60 * 10  # 10 minutes

@router.post("/ask")
async def ai_handle_question(
    payload: AIAgentAsk,
    background_tasks: BackgroundTasks,
    session: Session = Depends(get_db)
):
    # 1️⃣ Try to find answer from KB
    answer = ai_logic.find_answer(session, payload.question)
    if answer:
        notify_customer_simulated(payload.customer_name, answer)
        return {"status": "answered", "answer": answer}

    # 2️⃣ Escalate unknown question
    help_req = ai_logic.escalate_request(session, payload.customer_name, payload.question)

    # 3️⃣ Notify supervisor in background
    background_tasks.add_task(notify_supervisor_simulated, help_req.id, help_req.question)

    # 4️⃣ Watch for timeout (mark unresolved if still pending)
    background_tasks.add_task(_watch_timeout, help_req.id, HELP_REQUEST_TIMEOUT_SECONDS)

    # 5️⃣ Notify customer
    notify_customer_simulated(payload.customer_name, "Let me check with my supervisor and get back to you.")

    return {"status": "escalated", "request_id": help_req.id}


async def _watch_timeout(request_id: int, seconds: int):
    await asyncio.sleep(seconds)

    from app.database import engine
    from sqlmodel import Session
    from app.models import HelpRequest

    with Session(engine) as session:
        req = session.get(HelpRequest, request_id)
        if req and req.status == "pending":
            req.status = "unresolved"
            session.add(req)
            session.commit()
            print(f"[TIMEOUT] HelpRequest {request_id} marked unresolved after timeout.")
