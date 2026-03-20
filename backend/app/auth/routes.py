from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from app.database import get_session
from app.auth.schemas import LoginRequest, AdminLoginRequest, TableLoginRequest, TokenResponse
from app.auth.services import (
    authenticate_super_admin,
    authenticate_admin,
    authenticate_table,
    check_login_attempts,
    record_login_failure,
    reset_login_attempts,
)

router = APIRouter()


@router.post("/super-admin/login", response_model=TokenResponse)
def super_admin_login(request: LoginRequest):
    identifier = f"super_admin:{request.username}"

    if not check_login_attempts(identifier):
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="너무 많은 로그인 시도입니다. 잠시 후 다시 시도하세요.",
        )

    token = authenticate_super_admin(request.username, request.password)
    if not token:
        record_login_failure(identifier)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="사용자명 또는 비밀번호가 올바르지 않습니다",
        )

    reset_login_attempts(identifier)
    return TokenResponse(access_token=token)


@router.post("/admin/login", response_model=TokenResponse)
def admin_login(request: AdminLoginRequest, session: Session = Depends(get_session)):
    identifier = f"admin:{request.store_code}:{request.username}"

    if not check_login_attempts(identifier):
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="너무 많은 로그인 시도입니다. 잠시 후 다시 시도하세요.",
        )

    result = authenticate_admin(session, request.store_code, request.username, request.password)
    if result == "inactive":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="비활성화된 매장입니다",
        )
    if not result:
        record_login_failure(identifier)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="사용자명 또는 비밀번호가 올바르지 않습니다",
        )

    reset_login_attempts(identifier)
    return TokenResponse(access_token=result)


@router.post("/table/login", response_model=TokenResponse)
def table_login(request: TableLoginRequest, session: Session = Depends(get_session)):
    identifier = f"table:{request.store_code}:{request.table_number}"

    if not check_login_attempts(identifier):
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="너무 많은 로그인 시도입니다. 잠시 후 다시 시도하세요.",
        )

    result = authenticate_table(session, request.store_code, request.table_number, request.password)
    if result == "inactive":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="비활성화된 매장입니다")
    if not result:
        record_login_failure(identifier)
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="테이블 정보가 올바르지 않습니다")

    reset_login_attempts(identifier)
    return TokenResponse(access_token=result)
