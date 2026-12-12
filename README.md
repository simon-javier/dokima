# Dokima

Exam generator: React frontend + FastAPI backend.

## Structure

```
.
├── frontend/   # Vite + React + TypeScript + Mantine app
└── backend/    # Python API managed with uv (FastAPI + uvicorn)
```

## Frontend

```bash
cd frontend
npm install     # node_modules already present
npm run dev     # http://localhost:5173
```

## Backend

```bash
cd backend
uv run dokima   # http://127.0.0.1:8000, docs at /docs
```

See `frontend/README.md` and `backend/README.md` for details.
