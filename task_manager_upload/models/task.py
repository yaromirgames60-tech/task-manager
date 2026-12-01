from pydantic import BaseModel, field_validator
from typing import Optional, List


class Category(BaseModel):
    name: str
    color: str


class Task(BaseModel):
    title: str
    description: str
    is_completed: bool = False
    category: Category
    internal_note: str = "note"
    attachment_url: Optional[str] = None  

    @field_validator('title')
    @classmethod
    def validate_title(cls, v: str) -> str:
        if len(v) < 3:
            raise ValueError('min 3 simbols')
        return v


class TaskOut(BaseModel):
    id: int
    title: str
    description: str
    is_completed: bool
    category: Category
    attachment_url: Optional[str] = None


class UploadedFile(BaseModel):
    original_name: str
    saved_as: str
    url: str
    size: int


class UploadError(BaseModel):
    filename: str
    error: str


class UploadResponse(BaseModel):
    uploaded: List[UploadedFile]
    errors: List[UploadError]
    total_uploaded: int
    total_errors: int