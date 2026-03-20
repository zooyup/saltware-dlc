from pydantic import BaseModel, Field


class LoginRequest(BaseModel):
    username: str = Field(min_length=2, max_length=50)
    password: str = Field(min_length=4)


class AdminLoginRequest(BaseModel):
    store_code: str = Field(min_length=2, max_length=50)
    username: str = Field(min_length=2, max_length=50)
    password: str = Field(min_length=4)


class TableLoginRequest(BaseModel):
    store_code: str = Field(min_length=2, max_length=50)
    table_number: int = Field(ge=1)
    password: str = Field(min_length=4)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
