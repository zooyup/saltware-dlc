from __future__ import annotations
from datetime import datetime
from pydantic import BaseModel, Field


class CategoryCreateRequest(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    display_order: int = Field(default=0, ge=0)


class CategoryResponse(BaseModel):
    id: int
    name: str
    display_order: int
    created_at: datetime


class MenuItemCreateRequest(BaseModel):
    category_id: int
    name: str = Field(min_length=1, max_length=100)
    price: int = Field(ge=100, le=10000000)
    description: str = Field(default="", max_length=500)
    image_url: str = Field(default="", max_length=500)
    display_order: int = Field(default=0, ge=0)
    is_available: bool = Field(default=True)


class MenuItemUpdateRequest(BaseModel):
    category_id: int | None = None
    name: str | None = Field(default=None, min_length=1, max_length=100)
    price: int | None = Field(default=None, ge=100, le=10000000)
    description: str | None = Field(default=None, max_length=500)
    image_url: str | None = Field(default=None, max_length=500)
    display_order: int | None = Field(default=None, ge=0)
    is_available: bool | None = None


class MenuItemResponse(BaseModel):
    id: int
    category_id: int
    name: str
    price: int
    description: str
    image_url: str
    display_order: int
    is_available: bool
    created_at: datetime


class ReorderRequest(BaseModel):
    item_ids: list[int]
