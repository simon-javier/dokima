"""HTTP routes for the exams feature."""


from typing import Annotated

from fastapi import APIRouter, Form

from dokima.exams.prompts import generate_exam
from dokima.exams.schemas import ExamPayload, ExamQuestions

router = APIRouter(prefix="/api", tags=["exams"])


@router.post(
    "/exams",
    response_model=ExamQuestions,
    summary="Generate an Exam",
    description="Accepts a PDF plus the question counts and echoes what the server received.",
    response_description="The parsed multipart request",
)
def create_exam(exam_payload: Annotated[ExamPayload, Form()]):
    return generate_exam(exam_payload)
