from fastapi import FastAPI, Request
from app.database import init_db
from app.routers import ai_agent, supervisor_ui, help_requests, knowledge_base
from app.utils.livekit_integration import handle_webhook, router as livekit_router

app = FastAPI(title="Human-in-Loop AI Supervisor")

# Include routers
app.include_router(ai_agent.router, prefix="/ai")
app.include_router(help_requests.router, prefix="/help")
app.include_router(supervisor_ui.router, prefix="/supervisor")
app.include_router(knowledge_base.router, prefix="/kb")
app.include_router(livekit_router)

@app.get("/")
def read_root():
    return {"message": "✅ Server is running successfully!"}

@app.post("/livekit/webhook")
async def livekit_webhook(request: Request):
    body = await request.body()
    headers = request.headers
    return await handle_webhook(body, headers)

@app.on_event("startup")
def on_startup():
    init_db()
    print("Database initialized.")
