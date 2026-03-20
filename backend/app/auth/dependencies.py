from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.auth.services import decode_token

security = HTTPBearer()


def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    payload = decode_token(credentials.credentials)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="유효하지 않은 토큰입니다",
        )
    return payload


def require_super_admin(current_user: dict = Depends(get_current_user)) -> dict:
    if current_user.get("role") != "super_admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="슈퍼 관리자 권한이 필요합니다",
        )
    return current_user


def require_admin(current_user: dict = Depends(get_current_user)) -> dict:
    if current_user.get("role") != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="매장 관리자 권한이 필요합니다",
        )
    return current_user


def require_store_member(current_user: dict = Depends(get_current_user)) -> dict:
    """admin 또는 table 역할 모두 접근 가능 (메뉴 조회 등)"""
    if current_user.get("role") not in ("admin", "table"):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="매장 접근 권한이 필요합니다",
        )
    return current_user
