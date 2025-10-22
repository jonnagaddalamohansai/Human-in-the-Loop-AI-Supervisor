🧠 Human-in-the-Loop AI Supervisor
A mini-system inspired by Frontdesk’s Engineering Test, designed to simulate a Human-in-the-Loop AI Agent — capable of handling customer calls, escalating unknown queries to a human supervisor, learning new information, and updating its knowledge base dynamically.
🚀 Overview
This system simulates an AI receptionist for a salon business. 
If the AI doesn’t know an answer, it escalates to a human supervisor, who can respond via a simple web UI. 
The AI then follows up with the original caller (simulated) and learns the new information automatically.
🧩 Folder Structure

human_in_ai_loop/
│
├── Backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app entry point
│   │   ├── models.py            # SQLAlchemy models for HelpRequest & KnowledgeBase
│   │   ├── schemas.py           # Pydantic models for validation
│   │   ├── database.py          # DB setup and connection
│   │   └── routes/
│   │       └── help_requests.py # API routes for help requests
│   ├── utils/                   # Optional utility scripts
│   ├── helpdesk.db              # SQLite DB (auto-created)
│   ├── requirements.txt         # Backend dependencies
│   └── __init__.py
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx              # Main React app UI
│   │   ├── components/          # UI components (Table, Form, etc.)
│   │   └── main.jsx             # React entry point
│   ├── package.json             # Frontend dependencies
│   └── vite.config.ts           # Vite configuration
│
├── app.db / helpdesk.db         # SQLite databases for testing
├── populate_dummy_requests.py   # Script to seed sample help requests
├── requirements.txt             # Python dependencies
├── package.json                 # Root dev script configuration
└── README.md                    # Project documentation

⚙️ Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/jonnagaddalamohansai/Human-in-the-Loop-AI-Supervisor.git
cd human_in_ai_loop

2️⃣ Backend Setup (FastAPI)
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload

3️⃣ Frontend Setup (React + Vite)
cd frontend
npm install
npm run dev

4️⃣ Run Both Together
npm run start
🧠 Features

- AI Agent Simulation: Handles fake “calls” via console logs and triggers help requests.
- Help Request System: Tracks requests (Pending → Resolved/Unresolved).
- Supervisor Dashboard: View, respond, and resolve requests.
- Knowledge Base: Stores learned answers for future auto-replies.
- Lifecycle Management: Handles state transitions and timeouts cleanly.

🧮 Database Models
HelpRequest:
- id (Integer): Unique request ID
- question (String): Customer’s query
- status (String): Pending / Resolved / Unresolved
- response (String): Supervisor’s response (if any)
- created_at (DateTime): Timestamp

KnowledgeBase:
- id (Integer): Entry ID
- question (String): Learned question
- answer (String): Learned answer

🧪 Example Workflow

1. AI receives a customer query.
2. If not in knowledge base, creates a help request.
3. Supervisor views request and responds in UI.
4. AI sends follow-up and updates knowledge base.

🧰 Tech Stack

Frontend: React (Vite), TailwindCSS
Backend: FastAPI (Python)
Database: SQLite
State Management: REST APIs
Simulation: Console/Webhook Logs

💡 Future Improvements

- Integrate real call handling (LiveKit or Twilio)
- Supervisor notifications (WhatsApp/Email)
- Knowledge graph for semantic learning
- Persistent cloud DB (PostgreSQL/Firebase)
- Deploy using Render or Railway

👨💻 Author

Jonnagaddala Mohan Sai
📧 jonnagaddalamohansai@gmail.com
🔗 linkedin.com/in/jonnagaddala-mohan-sai-1218842a8

