# app/utils/ai_logic.py

from sqlmodel import Session
from app.models import KnowledgeBase, HelpRequest

def find_answer(session: Session, question: str) -> str | None:
    """
    Try to find a matching answer from the knowledge base.
    Returns the answer if found, otherwise None.
    """
    # Simple keyword match (you can improve with fuzzy search / embeddings)
    kb_entries = session.query(KnowledgeBase).all()
    for entry in kb_entries:
        if entry.question.lower() in question.lower():
            return entry.answer
    return None

def escalate_request(session: Session, customer_name: str, question: str) -> HelpRequest:
    """
    Create a pending HelpRequest for supervisor review.
    """
    help_req = HelpRequest(customer_name=customer_name, question=question)
    session.add(help_req)
    session.commit()
    session.refresh(help_req)
    return help_req
