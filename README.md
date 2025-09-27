Airport Management Service

Full-stack demo project with FastAPI, Weaviate + LangChain, and React + Vite.

Backend
- Python 3.10+
- FastAPI app with CRUD for flights and passengers
- Weaviate vector DB for documents (flights/passengers) and LangChain for NL queries
- Run: uvicorn app.main:app --reload --port 8000

Frontend
- React + Vite
- Run: npm run dev (http://localhost:5173)

Setup - Backend
1) cd backend
2) python -m venv .venv
3) . .venv/Scripts/activate (PowerShell: .venv\\Scripts\\Activate.ps1)
4) pip install -r requirements.txt
5) Create an env file with keys:
   - OPENAI_API_KEY=sk-...
   - WEAVIATE_URL=http://localhost:8080
   - WEAVIATE_API_KEY=
   (Note: If dotfiles are restricted, create env.example and copy to .env manually.)
6) Start: uvicorn app.main:app --reload --port 8000

Seed Demo Data (optional)
1) With the venv active: python -m app.seed_data

Setup - Frontend
1) cd frontend
2) npm install
3) npm run dev
4) Open http://localhost:5173

API Endpoints
- GET /health
- Flights: GET /flights, POST /flights, GET /flights/{id}, PUT /flights/{id}, DELETE /flights/{id}
- Passengers: GET /passengers, POST /passengers, GET /passengers/{id}, PUT /passengers/{id}, DELETE /passengers/{id}
- Query: POST /query (body: { "question": "Show flights from Pune to Delhi on Sept 12" })

Notes
- In-memory store is used for core CRUD; Weaviate is used for vector documents and retrieval.
- If Weaviate or OpenAI are not configured, /query returns a helpful message; CRUD still works.







