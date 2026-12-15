# Dokima API

FastAPI backend for the Dokima exam generator.

## Run

```bash
cd backend
uv run dokima
```

Serves on <http://127.0.0.1:8000> (auto-reload enabled).
Interactive docs: <http://127.0.0.1:8000/docs>

## Endpoints

- `GET /api/health` — liveness check
- `POST /api/exams` — accepts the exam form payload (PDF + question counts) and echoes it back

## Add a dependency

```bash
cd backend
uv add <package>
```
