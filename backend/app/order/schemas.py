from datetime import datetime
from pydantic import BaseModel, Field


class OrderItemRequest(BaseModel):
    menu_item_id: int
    quantity: int = Field(ge=1)


class OrderCreateRequest(BaseModel):
    table_id: int
    items: list[OrderItemRequest] = Field(min_length=1)


class OrderItemResponse(BaseModel):
    id: int
    menu_item_id: int
    menu_name: str
    quantity: int
    unit_price: int


class OrderResponse(BaseModel):
    id: int
    table_id: int
    order_number: str
    status: str
    total_amount: int
    items: list[OrderItemResponse] = []
    created_at: datetime


class OrderStatusRequest(BaseModel):
    status: str = Field(pattern="^(pending|preparing|completed)$")
