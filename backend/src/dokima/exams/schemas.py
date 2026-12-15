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

class ExamResponse(CamelModel):
    message: str
    filename: str
    content_type: str
    size: int
    mcq_count: int
    identification_count: int
    tf_count: int

class Recipe(BaseModel):
    recipe_name: str = Field(description="Name of the recipe.")
    ingredients: list[str] = Field(description="List of ingredients.")
    prep_time_minutes: int | None = Field(description="Prep time in minutes.")
