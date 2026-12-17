"""HTTP routes for the exams feature."""


from typing import Annotated

from fastapi import APIRouter, Form, Response

from dokima.exams.prompts import generate_exam
from dokima.exams.schemas import ExamPayload
from dokima.rendering.exam_pdf import render_exam_pdf

router = APIRouter(prefix="/api", tags=["exams"])


#TODO: this is temporary. still needs answer key template and use a link or a previewer instead of directly opening a pdf in a new tab.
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
    pdf_bytes = render_exam_pdf(exam)
    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={"Content-Disposition": 'inline; filename="exam.pdf"'},
    )
