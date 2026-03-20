from fastapi import APIRouter, Depends
from sqlmodel import Session
from app.database import get_session
from app.auth.dependencies import require_super_admin
from app.store.schemas import StoreCreateRequest, StoreResponse, StoreListResponse
from app.store.services import create_store, list_stores, toggle_store_status, delete_store

router = APIRouter()


@router.post("", response_model=StoreResponse)
def api_create_store(
    request: StoreCreateRequest,
    session: Session = Depends(get_session),
    _: dict = Depends(require_super_admin),
):
    store = create_store(session, request.store_code, request.admin_username, request.admin_password)
    return StoreResponse(
        id=store.id,
        store_code=store.store_code,
        name=store.name,
        is_active=store.is_active,
        created_at=store.created_at,
    )


@router.get("", response_model=StoreListResponse)
def api_list_stores(
    session: Session = Depends(get_session),
    _: dict = Depends(require_super_admin),
):
    stores = list_stores(session)
    return StoreListResponse(stores=stores)


@router.patch("/{store_id}/toggle", response_model=StoreResponse)
def api_toggle_store(
    store_id: int,
    session: Session = Depends(get_session),
    _: dict = Depends(require_super_admin),
):
    store = toggle_store_status(session, store_id)
    return StoreResponse(
        id=store.id,
        store_code=store.store_code,
        name=store.name,
        is_active=store.is_active,
        created_at=store.created_at,
    )


@router.delete("/{store_id}")
def api_delete_store(
    store_id: int,
    session: Session = Depends(get_session),
    _: dict = Depends(require_super_admin),
):
    delete_store(session, store_id)
    return {"message": "매장이 삭제되었습니다"}
