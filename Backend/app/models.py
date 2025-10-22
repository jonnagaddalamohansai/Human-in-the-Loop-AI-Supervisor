from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional

class HelpRequest(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    customer_name: str
    question: str
    answer: str = ""
    status: str = "pending"
    created_at: datetime = Field(default_factory=datetime.utcnow)
