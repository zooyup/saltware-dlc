from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field


class TableGroup(SQLModel, table=True):
    __tablename__ = "table_groups"

    id: Optional[int] = Field(default=None, primary_key=True)
    store_id: int = Field(foreign_key="stores.id", index=True)
    master_table_id: Optional[int] = Field(default=None)
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Table(SQLModel, table=True):
    __tablename__ = "tables"

    id: Optional[int] = Field(default=None, primary_key=True)
    store_id: int = Field(foreign_key="stores.id", index=True)
    table_number: int
    password_hash: str = Field(max_length=255)
    group_id: Optional[int] = Field(default=None, foreign_key="table_groups.id")
    created_at: datetime = Field(default_factory=datetime.utcnow)


class TableSession(SQLModel, table=True):
    __tablename__ = "table_sessions"

    id: Optional[int] = Field(default=None, primary_key=True)
    table_id: int = Field(foreign_key="tables.id", index=True)
    store_id: int = Field(foreign_key="stores.id", index=True)
    is_active: bool = Field(default=True)
    started_at: datetime = Field(default_factory=datetime.utcnow)
    completed_at: Optional[datetime] = Field(default=None)
