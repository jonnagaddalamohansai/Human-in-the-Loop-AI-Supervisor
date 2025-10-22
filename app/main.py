# app/main.py
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from app.database import init_db
from app.routers import ai_agent, supervisor_ui, help_requests, knowledge_base
from app.utils.livekit_integration import handle_webhook, router as livekit_router

# Initialize FastAPI app
app = FastAPI(title="Human-in-Loop AI Supervisor")

# Enable CORS for frontend running on Vite (port 5173)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # adjust if frontend runs elsewhere
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(ai_agent.router, prefix="/ai")
app.include_router(help_requests.router, prefix="/help")
app.include_router(supervisor_ui.router, prefix="/supervisor")
app.include_router(knowledge_base.router, prefix="/kb")
app.include_router(livekit_router)

# Root endpoint
@app.get("/")
def read_root():
    return {"message": "✅ Server is running successfully!"}

# LiveKit webhook endpoint
@app.post("/livekit/webhook")
async def livekit_webhook(request: Request):
    body = await request.body()
    headers = request.headers
    return await handle_webhook(body, headers)

# Startup event: initialize database
@app.on_event("startup")
def on_startup():
    init_db()
    print("Database initialized.")
