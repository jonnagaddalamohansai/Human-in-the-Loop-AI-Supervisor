# app/schemas.py
from pydantic import BaseModel

class AIAgentAsk(BaseModel):
    customer_name: str
    question: str
