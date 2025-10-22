from fastapi import APIRouter, HTTPException
from typing import List
from app.models import HelpRequest
from app.routers import knowledge_base


from app.database import get_db
from fastapi import Depends

router = APIRouter(prefix="/supervisor_ui", tags=["Supervisor UI"])

# View pending help requests
@router.get("/pending")
def get_pending_requests(db=Depends(get_db)):
    pending_requests = db.query(HelpRequest).filter(HelpRequest.status == "pending").all()
    return {"pending_requests": pending_requests}

# View all help requests (history)
@router.get("/history")
def get_request_history(db=Depends(get_db)):
    requests = db.query(HelpRequest).all()
    return {"requests": requests}

# Submit answer for a request
@router.post("/resolve/{request_id}")
def resolve_request(request_id: str, answer: str, db=Depends(get_db)):
    request = db.query(HelpRequest).filter(HelpRequest.id == request_id).first()
    if not request:
        raise HTTPException(status_code=404, detail="Request not found")
    
    request.answer = answer
    request.status = "resolved"
    db.commit()

    # Simulate AI texting customer
    print(f"[TO CUSTOMER] ({request.customer_name}): {answer}")

    # Update internal knowledge base (optional)
    # You can call a helper function here to save answer in KB
    print(f"[KB UPDATE] Learned answer for question: '{request.question}'")

    return {"message": "Request resolved successfully"}
