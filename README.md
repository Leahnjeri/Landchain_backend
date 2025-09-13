# LandChain Starter (FastAPI) - Auth MVP

Quick starter for the Land verification backend (FastAPI + SQLAlchemy async).
This includes minimal files for sign-up, login (JWT), and a protected `me` route.

## Quick start (Windows)
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
# edit .env to match your database credentials
uvicorn app.main:app --reload
```

## Quick start (macOS / Linux)
```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# edit .env to match your database credentials
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs after starting the server.