from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, Field


# POST: frontend থেকে যে ডেটা আসে
class BookCreate(BaseModel):
    title: str = Field(min_length=1, max_length=150)
    author: str = Field(min_length=1, max_length=100)


# PATCH: শুধু এই field-গুলো বদলানো যায়
class BookUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=150)
    author: Optional[str] = Field(default=None, min_length=1, max_length=100)


# Frontend-কে যে ডেটা ফেরত যায়
class BookResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    book_id: int
    title: str
    author: str
    status: Literal["Available", "Borrowed"]
