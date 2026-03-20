from datetime import datetime
from sqlmodel import Session, select
from fastapi import HTTPException, status
from app.store.models import Store
from app.auth.models import AdminUser
from app.auth.services import hash_password


def create_store(session: Session, store_code: str, admin_username: str, admin_password: str) -> Store:
    existing = session.exec(select(Store).where(Store.store_code == store_code)).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="이미 존재하는 매장 코드입니다",
        )

    store = Store(store_code=store_code, name=store_code)
    session.add(store)
    session.flush()

    admin_user = AdminUser(
        store_id=store.id,
        username=admin_username,
        password_hash=hash_password(admin_password),
    )
    session.add(admin_user)
    session.commit()
    session.refresh(store)
    return store


def list_stores(session: Session) -> list[dict]:
    stores = session.exec(select(Store).order_by(Store.created_at.desc())).all()
    result = []
    for store in stores:
        admin = session.exec(
            select(AdminUser).where(AdminUser.store_id == store.id)
        ).first()
        result.append({
            "id": store.id,
            "store_code": store.store_code,
            "name": store.name,
            "is_active": store.is_active,
            "created_at": store.created_at,
            "admin_username": admin.username if admin else None,
        })
    return result


def toggle_store_status(session: Session, store_id: int) -> Store:
    store = session.get(Store, store_id)
    if not store:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="매장을 찾을 수 없습니다",
        )
    store.is_active = not store.is_active
    store.updated_at = datetime.utcnow()
    session.add(store)
    session.commit()
    session.refresh(store)
    return store


def delete_store(session: Session, store_id: int):
    store = session.get(Store, store_id)
    if not store:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="매장을 찾을 수 없습니다",
        )
    admins = session.exec(select(AdminUser).where(AdminUser.store_id == store_id)).all()
    for admin in admins:
        session.delete(admin)
    session.delete(store)
    session.commit()
