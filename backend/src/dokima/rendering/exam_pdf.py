from dokima.exams.schemas import ExamQuestions
from dokima.rendering.renderer import render_typst


def render_exam_pdf(exam: ExamQuestions) -> bytes:
    data = exam.model_dump(mode="json", by_alias=True)
    return render_typst("exam.typ", data)
