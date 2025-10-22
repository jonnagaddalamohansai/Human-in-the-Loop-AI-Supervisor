from fastapi import APIRouter, Request, Header, HTTPException
from typing import Optional, Dict, Any

router = APIRouter(prefix="/livekit", tags=["LiveKit Webhook"])

VALID_TOKENS = ["testtoken", "your_livekit_secret_token"]

@router.post("/webhook")
async def handle_webhook(
    request: Request,
    authorization: Optional[str] = Header(None)
) -> Dict[str, Any]:
    """
    Simulated LiveKit webhook receiver for testing AI-agent events.
    """

    # --- 1. Validate token ---
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")

    token = authorization.split(" ")[1]
    if token not in VALID_TOKENS:
        raise HTTPException(status_code=403, detail="Invalid or unauthorized token")

    # --- 2. Parse request payload ---
    try:
        payload: Dict[str, Any] = await request.json()
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Invalid JSON: {e}")

    event_type = payload.get("event", "unknown")
    participant = (payload.get("participant") or {}).get("identity", "Unknown")

    # --- 3. Simulated event handling ---
    if event_type == "participant_joined":
        print(f"👋 Participant joined: {participant}")
        return {"message": f"Participant {participant} joined"}

    elif event_type == "participant_left":
        print(f"🚪 Participant left: {participant}")
        return {"message": f"Participant {participant} left"}

    elif event_type == "room_started":
        room_name = (payload.get("room") or {}).get("name", "Unnamed Room")
        print(f"🏠 Room started: {room_name}")
        return {"message": f"Room {room_name} started"}

    elif event_type == "room_ended":
        room_name = (payload.get("room") or {}).get("name", "Unnamed Room")
        print(f"🏁 Room ended: {room_name}")
        return {"message": f"Room {room_name} ended"}

    # --- 4. Default fallback ---
    print(f"⚠️ Unknown or test event: {event_type}")
    return {"message": f"Webhook processed for event '{event_type}'"}
