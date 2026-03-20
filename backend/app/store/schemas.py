from __future__ import annotations
import re
from datetime import datetime
from pydantic import BaseModel, Field, field_validator


class StoreCreateRequest(BaseModel):
    store_code: str = Field(min_length=2, max_length=50)
    admin_username: str = Field(min_length=2, max_length=50)
    admin_password: str = Field(min_length=4)

    @field_validator("store_code")
    @classmethod
    def validate_store_code(cls, v: str) -> str:
        if not re.match(r"^[a-z0-9\-]+$", v):
            raise ValueError("매장 코드는 영문 소문자, 숫자, 하이픈만 사용 가능합니다")
        return v

    @field_validator("admin_username")
    @classmethod
    def validate_username(cls, v: str) -> str:
        if not re.match(r"^[a-zA-Z0-9]+$", v):
            raise ValueError("사용자명은 영문, 숫자만 사용 가능합니다")
        return v


class StoreResponse(BaseModel):
    id: int
    store_code: str
    name: str
    is_active: bool
    created_at: datetime
    admin_username: str | None = None


class StoreListResponse(BaseModel):
    stores: list[StoreResponse]
