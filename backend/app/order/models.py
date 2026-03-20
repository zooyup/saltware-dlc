from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field


class Order(SQLModel, table=True):
    __tablename__ = "orders"

    id: Optional[int] = Field(default=None, primary_key=True)
    store_id: int = Field(foreign_key="stores.id", index=True)
    table_id: int = Field(foreign_key="tables.id", index=True)
    session_id: int = Field(foreign_key="table_sessions.id", index=True)
    order_number: str = Field(max_length=20)
    status: str = Field(default="pending", max_length=20)
    total_amount: int = Field(default=0)
    created_at: datetime = Field(default_factory=datetime.utcnow)


class OrderItem(SQLModel, table=True):
    __tablename__ = "order_items"

    id: Optional[int] = Field(default=None, primary_key=True)
    order_id: int = Field(foreign_key="orders.id", index=True)
    menu_item_id: int = Field(foreign_key="menu_items.id")
    menu_name: str = Field(max_length=100)
    quantity: int
    unit_price: int
