"""Request and response models for the exams feature."""

from typing import ClassVar

from fastapi import  UploadFile
from pydantic import BaseModel, ConfigDict, Field
from pydantic.alias_generators import to_camel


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
    answer: str = Field(description="Correct answer to the question.")

class IdentificationQuestion(CamelModel):
    question: str = Field(description="Identification question.")
    answer: str = Field(description="Correct answer to the question.")

class TrueFalseQuestion(CamelModel):
    question: str = Field(description="True or False question.")
    answer: bool = Field(description="Whether the question is true or false.")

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
