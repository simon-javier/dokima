"""Prompt text used when generating exams. """

from google import genai

from dokima.exams.schemas import ExamPayload, ExamQuestions


def generate_exam(exam_payload: ExamPayload) -> ExamQuestions:
    pdf_bytes = exam_payload.pdf_document.file.read()
    client = genai.Client()

    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=[
            {
                "type": "text",
                "text": (
                    "Read the attached PDF and generate exactly \n"
                    f"{exam_payload.mcq_count} multiple choice questions \n"
                    f"{exam_payload.identification_count} identification questions \n"
                    f"{exam_payload.tf_count} true or false questions \n"
                ),
            },
            {
                "type": "document",
                "mime_type": "application/pdf",
                "data": pdf_bytes,
                "resolution": "low",
                "processing": {
                    "type": "static",
                    "page_options": {
                        "content_layers": ["page_text", "page_image"]
                    }
                }
            }
        ],
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": ExamQuestions.model_json_schema()
        },
    )

    if interaction.output_text is None:
        raise RuntimeError("Model returned no text output")

    return ExamQuestions.model_validate_json(interaction.output_text)
