from __future__ import annotations
from fastapi import APIRouter, Depends, Query
from sqlmodel import Session
from app.database import get_session
from app.auth.dependencies import require_admin, require_store_member
from app.menu.schemas import (
    CategoryCreateRequest, CategoryResponse,
    MenuItemCreateRequest, MenuItemUpdateRequest, MenuItemResponse,
    ReorderRequest,
)
from app.menu import services

router = APIRouter()


@router.get("/categories", response_model=list[CategoryResponse])
def api_list_categories(session: Session = Depends(get_session), user: dict = Depends(require_store_member)):
    return services.list_categories(session, user["store_id"])


@router.post("/categories", response_model=CategoryResponse)
def api_create_category(req: CategoryCreateRequest, session: Session = Depends(get_session), user: dict = Depends(require_admin)):
    return services.create_category(session, user["store_id"], req.name, req.display_order)


@router.put("/categories/{category_id}", response_model=CategoryResponse)
def api_update_category(category_id: int, req: CategoryCreateRequest, session: Session = Depends(get_session), user: dict = Depends(require_admin)):
    return services.update_category(session, user["store_id"], category_id, req.name, req.display_order)


@router.delete("/categories/{category_id}")
def api_delete_category(category_id: int, session: Session = Depends(get_session), user: dict = Depends(require_admin)):
    services.delete_category(session, user["store_id"], category_id)
    return {"message": "카테고리가 삭제되었습니다"}


@router.get("/items", response_model=list[MenuItemResponse])
def api_list_items(category_id: int | None = Query(default=None), session: Session = Depends(get_session), user: dict = Depends(require_store_member)):
    return services.list_items(session, user["store_id"], category_id)


@router.post("/items", response_model=MenuItemResponse)
def api_create_item(req: MenuItemCreateRequest, session: Session = Depends(get_session), user: dict = Depends(require_admin)):
    return services.create_item(session, user["store_id"], req.model_dump())


@router.put("/items/{item_id}", response_model=MenuItemResponse)
def api_update_item(item_id: int, req: MenuItemUpdateRequest, session: Session = Depends(get_session), user: dict = Depends(require_admin)):
    return services.update_item(session, user["store_id"], item_id, req.model_dump(exclude_unset=True))


@router.delete("/items/{item_id}")
def api_delete_item(item_id: int, session: Session = Depends(get_session), user: dict = Depends(require_admin)):
    services.delete_item(session, user["store_id"], item_id)
    return {"message": "메뉴가 삭제되었습니다"}


@router.patch("/items/reorder")
def api_reorder_items(req: ReorderRequest, session: Session = Depends(get_session), user: dict = Depends(require_admin)):
    services.reorder_items(session, user["store_id"], req.item_ids)
    return {"message": "순서가 변경되었습니다"}
