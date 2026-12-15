"""Dokima API — FastAPI application."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from dokima.config import ALLOWED_ORIGINS
from dokima.exams.router import router as exams_router

app = FastAPI(title="Dokima API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(exams_router)


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


def main() -> None:
    """Run the API with `uv run dokima`."""
    import uvicorn

    uvicorn.run("dokima.main:app", host="127.0.0.1", port=8000, reload=True)
