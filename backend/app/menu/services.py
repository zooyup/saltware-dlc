from __future__ import annotations
from sqlmodel import Session, select
from fastapi import HTTPException, status
from app.menu.models import MenuCategory, MenuItem


def list_categories(session: Session, store_id: int) -> list[MenuCategory]:
    return list(session.exec(
        select(MenuCategory)
        .where(MenuCategory.store_id == store_id)
        .order_by(MenuCategory.display_order, MenuCategory.id)
    ).all())


def create_category(session: Session, store_id: int, name: str, display_order: int) -> MenuCategory:
    category = MenuCategory(store_id=store_id, name=name, display_order=display_order)
    session.add(category)
    session.commit()
    session.refresh(category)
    return category


def update_category(session: Session, store_id: int, category_id: int, name: str, display_order: int) -> MenuCategory:
    category = session.get(MenuCategory, category_id)
    if not category or category.store_id != store_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="카테고리를 찾을 수 없습니다")
    category.name = name
    category.display_order = display_order
    session.add(category)
    session.commit()
    session.refresh(category)
    return category


def delete_category(session: Session, store_id: int, category_id: int):
    category = session.get(MenuCategory, category_id)
    if not category or category.store_id != store_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="카테고리를 찾을 수 없습니다")
    items = session.exec(select(MenuItem).where(MenuItem.category_id == category_id)).all()
    for item in items:
        session.delete(item)
    session.delete(category)
    session.commit()


def list_items(session: Session, store_id: int, category_id: int | None = None) -> list[MenuItem]:
    query = select(MenuItem).where(MenuItem.store_id == store_id)
    if category_id is not None:
        query = query.where(MenuItem.category_id == category_id)
    return list(session.exec(query.order_by(MenuItem.display_order, MenuItem.id)).all())


def create_item(session: Session, store_id: int, data: dict) -> MenuItem:
    category = session.get(MenuCategory, data["category_id"])
    if not category or category.store_id != store_id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="잘못된 카테고리입니다")
    item = MenuItem(store_id=store_id, **data)
    session.add(item)
    session.commit()
    session.refresh(item)
    return item


def update_item(session: Session, store_id: int, item_id: int, data: dict) -> MenuItem:
    item = session.get(MenuItem, item_id)
    if not item or item.store_id != store_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="메뉴를 찾을 수 없습니다")
    for key, value in data.items():
        if value is not None:
            setattr(item, key, value)
    session.add(item)
    session.commit()
    session.refresh(item)
    return item


def delete_item(session: Session, store_id: int, item_id: int):
    item = session.get(MenuItem, item_id)
    if not item or item.store_id != store_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="메뉴를 찾을 수 없습니다")
    session.delete(item)
    session.commit()


def reorder_items(session: Session, store_id: int, item_ids: list[int]):
    for order, item_id in enumerate(item_ids):
        item = session.get(MenuItem, item_id)
        if item and item.store_id == store_id:
            item.display_order = order
            session.add(item)
    session.commit()
