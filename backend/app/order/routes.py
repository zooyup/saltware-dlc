from __future__ import annotations
from fastapi import APIRouter, Depends, Query
from sqlmodel import Session
from app.database import get_session
from app.auth.dependencies import require_admin, get_current_user
from app.order.schemas import OrderCreateRequest, OrderResponse, OrderStatusRequest
from app.order import services
from app.sse.manager import sse_manager

router = APIRouter()


@router.post("", response_model=OrderResponse)
def api_create_order(req: OrderCreateRequest, session: Session = Depends(get_session), user: dict = Depends(require_admin)):
    order = services.create_order(session, user["store_id"], req.table_id, [i.model_dump() for i in req.items])
    order_data = services.get_order_with_items(session, order.id)
    sse_manager.broadcast_to_store(user["store_id"], "order:new", order_data)
    return order_data


@router.get("/admin", response_model=list[OrderResponse])
def api_get_admin_orders(table_id: int | None = Query(default=None), session: Session = Depends(get_session), user: dict = Depends(require_admin)):
    return services.get_admin_orders(session, user["store_id"], table_id)


@router.patch("/{order_id}/status", response_model=OrderResponse)
def api_update_order_status(order_id: int, req: OrderStatusRequest, session: Session = Depends(get_session), user: dict = Depends(require_admin)):
    order = services.update_order_status(session, user["store_id"], order_id, req.status)
    order_data = services.get_order_with_items(session, order.id)
    sse_manager.broadcast_to_store(user["store_id"], "order:status", order_data)
    return order_data


@router.delete("/{order_id}")
def api_delete_order(order_id: int, session: Session = Depends(get_session), user: dict = Depends(require_admin)):
    table_id = services.delete_order(session, user["store_id"], order_id)
    sse_manager.broadcast_to_store(user["store_id"], "order:deleted", {"order_id": order_id, "table_id": table_id})
    return {"message": "주문이 삭제되었습니다"}


@router.get("/history", response_model=list[OrderResponse])
def api_get_order_history(
    table_id: int = Query(),
    date_from: str | None = Query(default=None),
    date_to: str | None = Query(default=None),
    session: Session = Depends(get_session),
    user: dict = Depends(require_admin),
):
    return services.get_order_history(session, user["store_id"], table_id, date_from, date_to)


# ---- Customer endpoints ----

@router.post("/customer", response_model=OrderResponse)
def api_customer_create_order(req: OrderCreateRequest, session: Session = Depends(get_session), user: dict = Depends(get_current_user)):
    if user.get("role") != "table":
        from fastapi import HTTPException as HE
        raise HE(status_code=403, detail="테이블 권한이 필요합니다")
    order = services.create_order(session, user["store_id"], user["table_id"], [i.model_dump() for i in req.items])
    order_data = services.get_order_with_items(session, order.id)
    sse_manager.broadcast_to_store(user["store_id"], "order:new", order_data)
    # Clear group cart if applicable
    if user.get("group_id"):
        from app.cart.services import clear_cart, unlock_cart
        clear_cart(session, user["group_id"])
        unlock_cart(session, user["table_id"])
        sse_manager.broadcast_to_group(user["group_id"], "cart:updated", {"items": [], "total": 0, "is_locked": False})
    return order_data


@router.get("/customer/session")
def api_customer_session_orders(
    cursor: int | None = Query(default=None),
    limit: int = Query(default=10, ge=1, le=50),
    session: Session = Depends(get_session),
    user: dict = Depends(get_current_user),
):
    if user.get("role") != "table":
        from fastapi import HTTPException as HE
        raise HE(status_code=403, detail="테이블 권한이 필요합니다")
    return services.get_customer_session_orders(session, user["store_id"], user["table_id"], cursor, limit)
