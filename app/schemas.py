from pydantic import BaseModel
from typing import Optional

class AIAgentAsk(BaseModel):
    customer_name: Optional[str] = None
    question: str

class HelpRequestCreate(BaseModel):
    customer_name: Optional[str] = None
    question: str

class SupervisorAnswer(BaseModel):
    answer: str
