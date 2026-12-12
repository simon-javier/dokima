"""Dokima API — FastAPI application."""

from typing import Annotated, ClassVar

from fastapi import FastAPI, File, Form, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict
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


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

class ExamResponse(BaseModel):
    model_config: ClassVar[ConfigDict] = ConfigDict(
        alias_generator=to_camel, populate_by_name=True
    )

    message: str
    filename: str
    content_type: str
    size: int
    mcq_count: int
    identification_count: int
    tf_count: int


@app.post(
    "/api/exams",
    response_model=ExamResponse,
    summary="Generate an Exam",
    description="Accepts a PDF plus the question counts and echoes what the server received.",
    response_description="The parsed multipart request",
    tags=["exams"],
  )
def create_exam(
    pdf_document: Annotated[UploadFile, File(..., alias="pdfDocument")],
    mcq_count: Annotated[int, Form(..., alias="mcqCount", ge=0)],
    identification_count: Annotated[int, Form(..., alias="identificationCount", ge=0)],
    tf_count: Annotated[int, Form(..., alias="tfCount", ge=0)],
) -> ExamResponse:
    return ExamResponse(
        message = "Exam request received",
        filename = pdf_document.filename or "upload.pdf",
        content_type = pdf_document.content_type or "application/octet_stream",
        size = pdf_document.size or 0,
        mcq_count = mcq_count,
        identification_count = identification_count,
        tf_count = tf_count,
    )


def main() -> None:
    """Run the API with `uv run dokima`."""
    import uvicorn

    uvicorn.run("dokima.main:app", host="127.0.0.1", port=8000, reload=True)
