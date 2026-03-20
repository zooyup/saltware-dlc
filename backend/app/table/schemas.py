from __future__ import annotations
from datetime import datetime
from pydantic import BaseModel, Field


class TableCreateRequest(BaseModel):
    table_number: int = Field(ge=1)
    password: str = Field(min_length=4)


class TableResponse(BaseModel):
    id: int
    table_number: int
    group_id: int | None = None
    total_amount: int = 0
    active_session_id: int | None = None
    created_at: datetime


class GroupCreateRequest(BaseModel):
    table_ids: list[int] = Field(min_length=2)
    master_table_id: int


class GroupResponse(BaseModel):
    id: int
    store_id: int
    master_table_id: int
    table_ids: list[int]
    created_at: datetime
