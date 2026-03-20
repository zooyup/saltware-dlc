from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field


class CartItem(SQLModel, table=True):
    __tablename__ = "cart_items"

    id: Optional[int] = Field(default=None, primary_key=True)
    group_id: int = Field(index=True)
    table_id: int = Field(foreign_key="tables.id")
    menu_item_id: int = Field(foreign_key="menu_items.id")
    menu_name: str = Field(max_length=100)
    quantity: int = Field(default=1)
    unit_price: int
    created_at: datetime = Field(default_factory=datetime.utcnow)


class CartLock(SQLModel, table=True):
    __tablename__ = "cart_locks"

    id: Optional[int] = Field(default=None, primary_key=True)
    group_id: int = Field(unique=True, index=True)
    locked_by_table_id: int
    created_at: datetime = Field(default_factory=datetime.utcnow)
