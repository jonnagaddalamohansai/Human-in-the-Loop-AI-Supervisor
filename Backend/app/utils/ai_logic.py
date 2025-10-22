from sqlmodel import Session, select
from ..models import KnowledgeBase

def find_answer(session: Session, question: str):
    q = question.strip().lower()
    statement = select(KnowledgeBase)
    results = session.exec(statement).all()
    # exact match first
    for kb in results:
        if kb.question.strip().lower() == q:
            return kb.answer
    # contains match
    for kb in results:
        if kb.question.strip().lower() in q or q in kb.question.strip().lower():
            return kb.answer
    return None
