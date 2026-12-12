"""Dokima API — FastAPI application."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field
from pydantic.alias_generators import to_camel

app = FastAPI(title="Dokima API", version="0.1.0")

# The Vite dev server is on a different origin, so the browser needs CORS.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ExamRequest(BaseModel):
    """Payload sent by the exam form in the frontend."""

    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)

    name: str
    email: str
    subject: str
    message: str = ""
    mcq_count: int = Field(default=10, ge=0)
    identification_count: int = Field(default=5, ge=0)
    tf_count: int = Field(default=5, ge=0)


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/exams")
def create_exam(payload: ExamRequest) -> dict[str, object]:
    return {"message": "Exam request received", "exam": payload.model_dump(by_alias=True)}


def main() -> None:
    """Run the API with `uv run dokima`."""
    import uvicorn

    uvicorn.run("dokima.main:app", host="127.0.0.1", port=8000, reload=True)
