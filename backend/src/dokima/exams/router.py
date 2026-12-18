"""HTTP routes for the exams feature."""


from pathlib import PurePath
import re
from typing import Annotated

from fastapi import APIRouter, Form, Response

from dokima.exams.prompts import generate_exam
from dokima.exams.schemas import ExamPayload
from dokima.rendering.bundle import render_exam_bundle

router = APIRouter(prefix="/api", tags=["exams"])

def _bundle_filename(upload_name: str | None) -> str:
    stem = PurePath((upload_name or "exam").replace("\\", "/")).stem
    stem = re.sub(r"[^A-Za-z0-9._-]+", "_", stem).strip("._-") or "exam"
    return f"exam-{stem}.zip"


@router.post(
    "/exams",
    response_class=Response,
    responses={200: {"content": {"application/pdf": {}}}},
    summary="Generate an Exam",
    description="Accepts a PDF plus the question counts and render the exam as PDF.",
    response_description="The parsed multipart request",
)
def create_exam(exam_payload: Annotated[ExamPayload, Form()]):
    exam = generate_exam(exam_payload)
    filename = _bundle_filename(exam_payload.pdf_document.filename)
    return Response(
        content=render_exam_bundle(exam),
        media_type="application/zip",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
