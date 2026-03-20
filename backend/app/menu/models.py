from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field


class MenuCategory(SQLModel, table=True):
    __tablename__ = "menu_categories"

    id: Optional[int] = Field(default=None, primary_key=True)
    store_id: int = Field(foreign_key="stores.id", index=True)
    name: str = Field(max_length=100)
    display_order: int = Field(default=0)
    created_at: datetime = Field(default_factory=datetime.utcnow)


class MenuItem(SQLModel, table=True):
    __tablename__ = "menu_items"

    id: Optional[int] = Field(default=None, primary_key=True)
    store_id: int = Field(foreign_key="stores.id", index=True)
    category_id: int = Field(foreign_key="menu_categories.id", index=True)
    name: str = Field(max_length=100)
    price: int
    description: str = Field(default="", max_length=500)
    image_url: str = Field(default="", max_length=500)
    display_order: int = Field(default=0)
    is_available: bool = Field(default=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
