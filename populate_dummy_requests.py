from datetime import datetime
from app.database import engine
from sqlmodel import Session
from app.models import HelpRequest

dummy_requests = [
    {"customer_name": "Alice", "question": "How can I reset my password?"},
    {"customer_name": "Bob", "question": "Where can I download the user guide?"},
    {"customer_name": "Charlie", "question": "How do I update my billing info?"}
]

with Session(engine) as session:
    for dr in dummy_requests:
        help_req = HelpRequest(
            customer_name=dr["customer_name"],
            question=dr["question"],
            status="pending",
            created_at=datetime.utcnow()
        )
        session.add(help_req)
    session.commit()

print("✅ Dummy requests added successfully!")
