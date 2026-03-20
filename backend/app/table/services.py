from datetime import datetime
from sqlmodel import Session, select, func
from fastapi import HTTPException, status
from app.table.models import Table, TableGroup, TableSession
from app.order.models import Order
from app.auth.services import hash_password


def create_table(session: Session, store_id: int, table_number: int, password: str) -> Table:
    existing = session.exec(
        select(Table).where(Table.store_id == store_id, Table.table_number == table_number)
    ).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="이미 존재하는 테이블 번호입니다")
    table = Table(store_id=store_id, table_number=table_number, password_hash=hash_password(password))
    session.add(table)
    session.commit()
    session.refresh(table)
    return table


def list_tables(session: Session, store_id: int) -> list[dict]:
    tables = session.exec(select(Table).where(Table.store_id == store_id).order_by(Table.table_number)).all()
    result = []
    for table in tables:
        active_session = session.exec(
            select(TableSession).where(TableSession.table_id == table.id, TableSession.is_active == True)
        ).first()
        total = 0
        if active_session:
            total_result = session.exec(
                select(func.coalesce(func.sum(Order.total_amount), 0))
                .where(Order.session_id == active_session.id)
            ).one()
            total = total_result
        result.append({
            "id": table.id,
            "table_number": table.table_number,
            "group_id": table.group_id,
            "total_amount": total,
            "active_session_id": active_session.id if active_session else None,
            "created_at": table.created_at,
        })
    return result


def complete_table_session(session: Session, store_id: int, table_id: int):
    table = session.get(Table, table_id)
    if not table or table.store_id != store_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="테이블을 찾을 수 없습니다")
    active_session = session.exec(
        select(TableSession).where(TableSession.table_id == table_id, TableSession.is_active == True)
    ).first()
    if not active_session:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="활성 세션이 없습니다")
    active_session.is_active = False
    active_session.completed_at = datetime.utcnow()
    session.add(active_session)
    session.commit()


def complete_group(session: Session, store_id: int, group_id: int) -> list[int]:
    """그룹 내 모든 테이블 이용 완료 + 그룹 해제"""
    group = session.get(TableGroup, group_id)
    if not group or group.store_id != store_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="그룹을 찾을 수 없습니다")

    tables = session.exec(select(Table).where(Table.group_id == group_id)).all()
    completed_table_ids = []
    now = datetime.utcnow()

    for table in tables:
        # 각 테이블의 활성 세션 종료
        active_session = session.exec(
            select(TableSession).where(TableSession.table_id == table.id, TableSession.is_active == True)
        ).first()
        if active_session:
            active_session.is_active = False
            active_session.completed_at = now
            session.add(active_session)
        # 그룹 해제
        table.group_id = None
        session.add(table)
        completed_table_ids.append(table.id)

    session.delete(group)
    session.commit()
    return completed_table_ids


def create_group(session: Session, store_id: int, table_ids: list[int], master_table_id: int) -> TableGroup:
    if master_table_id not in table_ids:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="대표 테이블은 그룹에 포함되어야 합니다")
    for tid in table_ids:
        table = session.get(Table, tid)
        if not table or table.store_id != store_id:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"테이블 {tid}를 찾을 수 없습니다")
        if table.group_id is not None:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"테이블 {table.table_number}은 이미 그룹에 속해 있습니다")
    group = TableGroup(store_id=store_id, master_table_id=master_table_id)
    session.add(group)
    session.flush()
    for tid in table_ids:
        table = session.get(Table, tid)
        table.group_id = group.id
        session.add(table)
    session.commit()
    session.refresh(group)
    return group


def delete_group(session: Session, store_id: int, group_id: int):
    group = session.get(TableGroup, group_id)
    if not group or group.store_id != store_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="그룹을 찾을 수 없습니다")
    tables = session.exec(select(Table).where(Table.group_id == group_id)).all()
    for table in tables:
        table.group_id = None
        session.add(table)
    session.delete(group)
    session.commit()


def list_groups(session: Session, store_id: int) -> list[dict]:
    groups = session.exec(select(TableGroup).where(TableGroup.store_id == store_id)).all()
    result = []
    for group in groups:
        tables = session.exec(select(Table).where(Table.group_id == group.id)).all()
        result.append({
            "id": group.id,
            "store_id": group.store_id,
            "master_table_id": group.master_table_id,
            "table_ids": [t.id for t in tables],
            "created_at": group.created_at,
        })
    return result


def delete_table(session: Session, store_id: int, table_id: int):
    table = session.get(Table, table_id)
    if not table or table.store_id != store_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="테이블을 찾을 수 없습니다")
    session.delete(table)
    session.commit()
