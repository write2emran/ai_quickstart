# AI Quickstart (FastAPI + React + Claude API)

A small full-stack AI app with two modes:
- **Chat**: streaming conversation with Claude.
- **Docs Q&A**: answers questions using the Markdown files in `backend/docs/`.

## Stack
- Backend: Python, FastAPI, Anthropic Python SDK
- Frontend: React with Vite

## Setup

### 1. Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env               # then add your ANTHROPIC_API_KEY
uvicorn main:app --reload --port 8000
```
Check it works: open http://localhost:8000/docs

### 2. Frontend
In a second terminal:
```bash
cd frontend
npm install
npm run dev
```
Open http://localhost:5173

## Try it
- Chat mode: ask anything.
- Docs mode: ask "What is the return policy?" (answered from `backend/docs/sample.md`).

Add your own `.md` files to `backend/docs/` to ask questions about them.

## Next steps
- Replace whole-document stuffing with embeddings and retrieval once you have more documents.
- Add auth and chat history storage.
- Deploy the backend (Render or Railway) and frontend (Vercel), setting `VITE_API_URL` to the backend URL.
