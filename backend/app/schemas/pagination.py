from typing import Generic, TypeVar

from pydantic import Field

from app.schemas.base import APIResponse


T = TypeVar("T")


class PaginatedResponse(APIResponse, Generic[T]):
    items: list[T]
    total: int = Field(ge=0)
    page: int = Field(ge=1)
    limit: int = Field(ge=1)
    total_pages: int = Field(ge=0)
