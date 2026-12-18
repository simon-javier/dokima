"""Request and response models for the exams feature."""

import re
from typing import ClassVar, Self

from fastapi import  UploadFile
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator
from pydantic.alias_generators import to_camel

_UNICODE_ESCAPE = re.compile(r"\\u([0-9a-fA-F]{4})")

def _decode_unicode_escapes(value: str) -> str:
    return _UNICODE_ESCAPE.sub(
        lambda match: chr(int(match.group(1), 16)),
        value
    )

class CamelModel(BaseModel):
    """Base model that accepts snake_case input and emits camelCase JSON."""

    model_config: ClassVar[ConfigDict] = ConfigDict(
        alias_generator=to_camel, populate_by_name=True
    )


class ExamPayload(CamelModel):
    pdf_document: UploadFile
    mcq_count: int = Field(ge=0)
    identification_count: int = Field(ge=0)
    tf_count: int = Field(ge=0)

class MultipleChoiceQuestion(CamelModel):
    question: str = Field(description="Multiple choice question.")
    choices: list[str] = Field(min_length=4, max_length=4, description="List of choices.")
    answer: str = Field(description=(
    "Exact text of the correct choice, copied verbatim from choices. "
    "Do not return a letter or a Unicode escape sequence."
    ))

    @field_validator("question", "answer")
    @classmethod
    def normalize_text(cls, value:str) -> str:
        return _decode_unicode_escapes(value)

    @field_validator("choices")
    @classmethod
    def normalize_choices(cls, value: list[str]) -> list[str]:
        return [_decode_unicode_escapes(choice) for choice in value]

    @model_validator(mode="after")
    def resolve_answer_to_choice(self) -> Self:
        answer = self.answer.strip()
        for choice in self.choices:
            if choice.strip().casefold() == answer.casefold():
                self.answer = choice
                return self

        labels = "ABCD"
        match = re.match(
            r"^\(?([A-D])\)?(?:[.):\-\s]+(.*))?$",
            answer,
            re.IGNORECASE,
        )
        if match:
            index = labels.index(match.group(1).upper())
            remainder = (match.group(2) or "").strip()
            choice = self.choices[index]
            if not remainder or remainder.casefold() == choice.strip().casefold():
                self.answer = choice
                return self

        raise ValueError(
            f"MCQ answer {self.answer!r} does not match any choice {self.choices!r}"
        )


class IdentificationQuestion(CamelModel):
    question: str = Field(description="Identification question.")
    answer: str = Field(description="Correct answer to the question.")

    @field_validator("question", "answer")
    @classmethod
    def normalize_text(cls, value:str) -> str:
        return _decode_unicode_escapes(value)

class TrueFalseQuestion(CamelModel):
    question: str = Field(description="True or False question.")
    answer: bool = Field(description="Whether the question is true or false.")

    @field_validator("question")
    @classmethod
    def normalize_text(cls, value:str) -> str:
        return _decode_unicode_escapes(value)

class ExamQuestions(CamelModel):
    mcqs: list[MultipleChoiceQuestion] = Field(
        description="The generated multiple-choice questions."
    )
    identification: list[IdentificationQuestion] = Field(
        description="The generated identification questions."
    )
    true_false: list[TrueFalseQuestion] = Field(
        description="The generated true/false questions."
    )
