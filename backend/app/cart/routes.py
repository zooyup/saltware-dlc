from fastapi import APIRouter, Depends
from sqlmodel import Session
from app.database import get_session
from app.auth.dependencies import get_current_user
from app.cart.schemas import CartItemAddRequest, CartItemUpdateRequest, CartResponse
from app.cart import services
from app.sse.manager import sse_manager

router = APIRouter()


def _require_table(user: dict = Depends(get_current_user)) -> dict:
    if user.get("role") != "table":
        from fastapi import HTTPException, status
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="테이블 권한이 필요합니다")
    return user


@router.get("", response_model=CartResponse)
def api_get_cart(session: Session = Depends(get_session), user: dict = Depends(_require_table)):
    return services.get_cart(session, user["table_id"], user["store_id"])


@router.post("/items", response_model=CartResponse)
def api_add_cart_item(req: CartItemAddRequest, session: Session = Depends(get_session), user: dict = Depends(_require_table)):
    cart = services.add_item(session, user["table_id"], user["store_id"], req.menu_item_id, req.quantity)
    if user.get("group_id"):
        sse_manager.broadcast_to_group(user["group_id"], "cart:updated", cart)
    return cart


@router.patch("/items/{cart_item_id}", response_model=CartResponse)
def api_update_cart_item(cart_item_id: int, req: CartItemUpdateRequest, session: Session = Depends(get_session), user: dict = Depends(_require_table)):
    cart = services.update_item_quantity(session, user["table_id"], user["store_id"], cart_item_id, req.quantity)
    if user.get("group_id"):
        sse_manager.broadcast_to_group(user["group_id"], "cart:updated", cart)
    return cart


@router.delete("/items/{cart_item_id}", response_model=CartResponse)
def api_remove_cart_item(cart_item_id: int, session: Session = Depends(get_session), user: dict = Depends(_require_table)):
    cart = services.remove_item(session, user["table_id"], user["store_id"], cart_item_id)
    if user.get("group_id"):
        sse_manager.broadcast_to_group(user["group_id"], "cart:updated", cart)
    return cart


@router.delete("")
def api_clear_cart(session: Session = Depends(get_session), user: dict = Depends(_require_table)):
    if user.get("group_id"):
        services.clear_cart(session, user["group_id"])
        sse_manager.broadcast_to_group(user["group_id"], "cart:updated", {"items": [], "total": 0, "is_locked": False})
    return {"message": "장바구니가 비워졌습니다"}


@router.post("/lock")
def api_lock_cart(session: Session = Depends(get_session), user: dict = Depends(_require_table)):
    success = services.lock_cart(session, user["table_id"])
    if not success:
        from fastapi import HTTPException, status
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="이미 잠금 상태입니다")
    if user.get("group_id"):
        sse_manager.broadcast_to_group(user["group_id"], "cart:locked", {"is_locked": True, "locked_by_table_id": user["table_id"]})
    return {"message": "잠금 완료"}


@router.post("/unlock")
def api_unlock_cart(session: Session = Depends(get_session), user: dict = Depends(_require_table)):
    services.unlock_cart(session, user["table_id"])
    if user.get("group_id"):
        sse_manager.broadcast_to_group(user["group_id"], "cart:locked", {"is_locked": False, "locked_by_table_id": None})
    return {"message": "잠금 해제"}
