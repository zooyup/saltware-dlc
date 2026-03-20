from __future__ import annotations
from sqlmodel import Session, select
from fastapi import HTTPException, status
from app.cart.models import CartItem, CartLock
from app.menu.models import MenuItem
from app.table.models import Table


def _get_group_id(session: Session, table_id: int) -> int | None:
    table = session.get(Table, table_id)
    return table.group_id if table else None


def get_cart(session: Session, table_id: int, store_id: int) -> dict:
    group_id = _get_group_id(session, table_id)
    if not group_id:
        return {"items": [], "total": 0, "is_locked": False, "locked_by_table_id": None}

    items = session.exec(select(CartItem).where(CartItem.group_id == group_id)).all()
    lock = session.exec(select(CartLock).where(CartLock.group_id == group_id)).first()

    item_list = []
    for item in items:
        table = session.get(Table, item.table_id)
        item_list.append({
            "id": item.id,
            "table_id": item.table_id,
            "menu_item_id": item.menu_item_id,
            "menu_name": item.menu_name,
            "quantity": item.quantity,
            "unit_price": item.unit_price,
            "table_number": table.table_number if table else None,
        })

    total = sum(i["unit_price"] * i["quantity"] for i in item_list)
    return {
        "items": item_list,
        "total": total,
        "is_locked": lock is not None,
        "locked_by_table_id": lock.locked_by_table_id if lock else None,
    }


def add_item(session: Session, table_id: int, store_id: int, menu_item_id: int, quantity: int) -> dict:
    group_id = _get_group_id(session, table_id)
    if not group_id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="그룹에 속하지 않은 테이블입니다")

    menu_item = session.get(MenuItem, menu_item_id)
    if not menu_item or menu_item.store_id != store_id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="메뉴를 찾을 수 없습니다")

    existing = session.exec(
        select(CartItem).where(
            CartItem.group_id == group_id,
            CartItem.table_id == table_id,
            CartItem.menu_item_id == menu_item_id,
        )
    ).first()

    if existing:
        existing.quantity += quantity
        session.add(existing)
    else:
        cart_item = CartItem(
            group_id=group_id, table_id=table_id,
            menu_item_id=menu_item.id, menu_name=menu_item.name,
            quantity=quantity, unit_price=menu_item.price,
        )
        session.add(cart_item)

    session.commit()
    return get_cart(session, table_id, store_id)


def update_item_quantity(session: Session, table_id: int, store_id: int, cart_item_id: int, quantity: int) -> dict:
    item = session.get(CartItem, cart_item_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="장바구니 항목을 찾을 수 없습니다")
    item.quantity = quantity
    session.add(item)
    session.commit()
    return get_cart(session, table_id, store_id)


def remove_item(session: Session, table_id: int, store_id: int, cart_item_id: int) -> dict:
    item = session.get(CartItem, cart_item_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="장바구니 항목을 찾을 수 없습니다")
    session.delete(item)
    session.commit()
    return get_cart(session, table_id, store_id)


def clear_cart(session: Session, group_id: int):
    items = session.exec(select(CartItem).where(CartItem.group_id == group_id)).all()
    for item in items:
        session.delete(item)
    session.commit()


def lock_cart(session: Session, table_id: int) -> bool:
    group_id = _get_group_id(session, table_id)
    if not group_id:
        return False
    existing = session.exec(select(CartLock).where(CartLock.group_id == group_id)).first()
    if existing:
        return False
    lock = CartLock(group_id=group_id, locked_by_table_id=table_id)
    session.add(lock)
    session.commit()
    return True


def unlock_cart(session: Session, table_id: int):
    group_id = _get_group_id(session, table_id)
    if not group_id:
        return
    lock = session.exec(select(CartLock).where(CartLock.group_id == group_id)).first()
    if lock:
        session.delete(lock)
        session.commit()
