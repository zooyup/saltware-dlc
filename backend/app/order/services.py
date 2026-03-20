from __future__ import annotations
from datetime import datetime
from sqlmodel import Session, select, func
from fastapi import HTTPException, status
from app.order.models import Order, OrderItem
from app.menu.models import MenuItem
from app.table.models import Table, TableSession


VALID_TRANSITIONS = {
    "pending": ["preparing"],
    "preparing": ["completed"],
    "completed": [],
}


def get_or_create_session(session: Session, table_id: int, store_id: int) -> TableSession:
    active = session.exec(
        select(TableSession).where(TableSession.table_id == table_id, TableSession.is_active == True)
    ).first()
    if active:
        return active
    new_session = TableSession(table_id=table_id, store_id=store_id)
    session.add(new_session)
    session.flush()
    return new_session


def get_next_order_number(session: Session, store_id: int) -> str:
    last_order = session.exec(
        select(Order).where(Order.store_id == store_id).order_by(Order.id.desc())
    ).first()
    if not last_order:
        return "ORD-001"
    try:
        num = int(last_order.order_number.split("-")[1])
        return f"ORD-{num + 1:03d}"
    except (IndexError, ValueError):
        return "ORD-001"


def create_order(session: Session, store_id: int, table_id: int, items_data: list[dict]) -> Order:
    table = session.get(Table, table_id)
    if not table or table.store_id != store_id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="잘못된 테이블입니다")

    table_session = get_or_create_session(session, table_id, store_id)
    order_number = get_next_order_number(session, store_id)
    total = 0
    order_items = []

    for item_data in items_data:
        menu_item = session.get(MenuItem, item_data["menu_item_id"])
        if not menu_item or menu_item.store_id != store_id:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"메뉴 {item_data['menu_item_id']}을 찾을 수 없습니다")
        subtotal = menu_item.price * item_data["quantity"]
        total += subtotal
        order_items.append({
            "menu_item_id": menu_item.id,
            "menu_name": menu_item.name,
            "quantity": item_data["quantity"],
            "unit_price": menu_item.price,
        })

    order = Order(
        store_id=store_id,
        table_id=table_id,
        session_id=table_session.id,
        order_number=order_number,
        total_amount=total,
    )
    session.add(order)
    session.flush()

    for oi_data in order_items:
        oi = OrderItem(order_id=order.id, **oi_data)
        session.add(oi)

    session.commit()
    session.refresh(order)
    return order


def get_order_with_items(session: Session, order_id: int) -> dict | None:
    order = session.get(Order, order_id)
    if not order:
        return None
    items = session.exec(select(OrderItem).where(OrderItem.order_id == order.id)).all()
    return {
        "id": order.id,
        "table_id": order.table_id,
        "order_number": order.order_number,
        "status": order.status,
        "total_amount": order.total_amount,
        "items": [{"id": i.id, "menu_item_id": i.menu_item_id, "menu_name": i.menu_name, "quantity": i.quantity, "unit_price": i.unit_price} for i in items],
        "created_at": order.created_at,
    }


def get_admin_orders(session: Session, store_id: int, table_id: int | None = None) -> list[dict]:
    query = select(Order).where(Order.store_id == store_id)
    if table_id:
        query = query.where(Order.table_id == table_id)

    active_sessions = session.exec(
        select(TableSession.id).where(TableSession.store_id == store_id, TableSession.is_active == True)
    ).all()

    if active_sessions:
        query = query.where(Order.session_id.in_(active_sessions))

    orders = session.exec(query.order_by(Order.created_at.desc())).all()
    result = []
    for order in orders:
        items = session.exec(select(OrderItem).where(OrderItem.order_id == order.id)).all()
        result.append({
            "id": order.id,
            "table_id": order.table_id,
            "order_number": order.order_number,
            "status": order.status,
            "total_amount": order.total_amount,
            "items": [{"id": i.id, "menu_item_id": i.menu_item_id, "menu_name": i.menu_name, "quantity": i.quantity, "unit_price": i.unit_price} for i in items],
            "created_at": order.created_at,
        })
    return result


def update_order_status(session: Session, store_id: int, order_id: int, new_status: str) -> Order:
    order = session.get(Order, order_id)
    if not order or order.store_id != store_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="주문을 찾을 수 없습니다")
    if new_status not in VALID_TRANSITIONS.get(order.status, []):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"'{order.status}'에서 '{new_status}'로 변경할 수 없습니다")
    order.status = new_status
    session.add(order)
    session.commit()
    session.refresh(order)
    return order


def delete_order(session: Session, store_id: int, order_id: int):
    order = session.get(Order, order_id)
    if not order or order.store_id != store_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="주문을 찾을 수 없습니다")
    items = session.exec(select(OrderItem).where(OrderItem.order_id == order_id)).all()
    for item in items:
        session.delete(item)
    table_id = order.table_id
    session.delete(order)
    session.commit()
    return table_id


def get_order_history(session: Session, store_id: int, table_id: int, date_from: str | None = None, date_to: str | None = None) -> list[dict]:
    completed_sessions = session.exec(
        select(TableSession).where(
            TableSession.store_id == store_id,
            TableSession.table_id == table_id,
            TableSession.is_active == False,
        )
    ).all()
    session_ids = [s.id for s in completed_sessions]
    if not session_ids:
        return []

    query = select(Order).where(Order.session_id.in_(session_ids))
    if date_from:
        query = query.where(Order.created_at >= datetime.fromisoformat(date_from))
    if date_to:
        query = query.where(Order.created_at <= datetime.fromisoformat(date_to + "T23:59:59"))

    orders = session.exec(query.order_by(Order.created_at.desc())).all()
    result = []
    for order in orders:
        items = session.exec(select(OrderItem).where(OrderItem.order_id == order.id)).all()
        ts = next((s for s in completed_sessions if s.id == order.session_id), None)
        result.append({
            "id": order.id,
            "table_id": order.table_id,
            "order_number": order.order_number,
            "status": order.status,
            "total_amount": order.total_amount,
            "items": [{"id": i.id, "menu_item_id": i.menu_item_id, "menu_name": i.menu_name, "quantity": i.quantity, "unit_price": i.unit_price} for i in items],
            "created_at": order.created_at,
            "completed_at": ts.completed_at if ts else None,
        })
    return result


def get_customer_session_orders(session: Session, store_id: int, table_id: int, cursor: int | None = None, limit: int = 10) -> dict:
    # 그룹 소속이면 그룹 내 모든 테이블의 활성 세션 주문을 조회
    table = session.get(Table, table_id)
    if table and table.group_id:
        group_tables = session.exec(
            select(Table).where(Table.group_id == table.group_id)
        ).all()
        group_table_ids = [t.id for t in group_tables]
        active_sessions = session.exec(
            select(TableSession).where(
                TableSession.table_id.in_(group_table_ids),
                TableSession.is_active == True,
            )
        ).all()
    else:
        active_sessions = session.exec(
            select(TableSession).where(TableSession.table_id == table_id, TableSession.is_active == True)
        ).all()

    if not active_sessions:
        return {"orders": [], "next_cursor": None}

    session_ids = [s.id for s in active_sessions]
    query = select(Order).where(Order.session_id.in_(session_ids))
    if cursor:
        query = query.where(Order.id < cursor)
    orders = session.exec(query.order_by(Order.id.desc()).limit(limit + 1)).all()

    has_more = len(orders) > limit
    orders = orders[:limit]
    next_cursor = orders[-1].id if has_more and orders else None

    # 테이블 번호 매핑
    table_number_map = {}
    result = []
    for order in orders:
        if order.table_id not in table_number_map:
            t = session.get(Table, order.table_id)
            table_number_map[order.table_id] = t.table_number if t else None
        items = session.exec(select(OrderItem).where(OrderItem.order_id == order.id)).all()
        result.append({
            "id": order.id,
            "table_id": order.table_id,
            "table_number": table_number_map.get(order.table_id),
            "order_number": order.order_number,
            "status": order.status,
            "total_amount": order.total_amount,
            "items": [{"id": i.id, "menu_item_id": i.menu_item_id, "menu_name": i.menu_name, "quantity": i.quantity, "unit_price": i.unit_price} for i in items],
            "created_at": order.created_at,
        })
    return {"orders": result, "next_cursor": next_cursor}
