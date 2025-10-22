# app/utils/ai_logic.py
from sqlmodel import Session

def find_answer(session: Session, question: str) -> str | None:
    from app.models import KnowledgeBase  # local import
    kb_entry = session.query(KnowledgeBase).filter(KnowledgeBase.question == question).first()
    return kb_entry.answer if kb_entry else None

def escalate_request(session: Session, customer_name: str, question: str):
    from app.models import HelpRequest  # local import
    help_req = HelpRequest(customer_name=customer_name, question=question)
    session.add(help_req)
    session.commit()
    session.refresh(help_req)
    return help_req
