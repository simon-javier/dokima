import io
import zipfile

from dokima.exams.schemas import ExamQuestions
from dokima.rendering.exam_pdf import render_answer_key_pdf, render_exam_pdf


def render_exam_bundle(exam: ExamQuestions) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as zf:
        zf.writestr("exam.pdf", render_exam_pdf(exam))
        zf.writestr("answer-key.pdf", render_answer_key_pdf(exam))
    return buf.getvalue()
