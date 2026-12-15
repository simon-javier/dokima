"""Prompt text used when generating exams. """

from google import genai

from dokima.exams.schemas import ExamPayload, Recipe


def generate_exam(exam_payload: ExamPayload) -> Recipe:  # pyright: ignore[reportUnusedParameter]
    client = genai.Client()

    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input="Give me a recipe for chicken adobo",
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": Recipe.model_json_schema()
        },
    )

    if interaction.output_text is None:
        raise RuntimeError("Model returned no text output")

    return Recipe.model_validate_json(interaction.output_text)
