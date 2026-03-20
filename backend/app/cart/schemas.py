from __future__ import annotations
from datetime import datetime
from pydantic import BaseModel, Field


class CartItemAddRequest(BaseModel):
    menu_item_id: int
    quantity: int = Field(ge=1, default=1)


class CartItemUpdateRequest(BaseModel):
    quantity: int = Field(ge=1)


class CartItemResponse(BaseModel):
    id: int
    table_id: int
    menu_item_id: int
    menu_name: str
    quantity: int
    unit_price: int
    table_number: int | None = None


class CartResponse(BaseModel):
    items: list[CartItemResponse]
    total: int
    is_locked: bool = False
    locked_by_table_id: int | None = None
