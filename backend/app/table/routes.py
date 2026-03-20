from fastapi import APIRouter, Depends
from sqlmodel import Session
from app.database import get_session
from app.auth.dependencies import require_admin
from app.table.schemas import TableCreateRequest, TableResponse, GroupCreateRequest, GroupResponse
from app.table import services
from app.sse.manager import sse_manager

router = APIRouter()


@router.post("", response_model=TableResponse)
def api_create_table(req: TableCreateRequest, session: Session = Depends(get_session), user: dict = Depends(require_admin)):
    table = services.create_table(session, user["store_id"], req.table_number, req.password)
    return TableResponse(id=table.id, table_number=table.table_number, created_at=table.created_at)


@router.get("", response_model=list[TableResponse])
def api_list_tables(session: Session = Depends(get_session), user: dict = Depends(require_admin)):
    return services.list_tables(session, user["store_id"])


@router.post("/{table_id}/complete")
def api_complete_table(table_id: int, session: Session = Depends(get_session), user: dict = Depends(require_admin)):
    services.complete_table_session(session, user["store_id"], table_id)
    sse_manager.broadcast_to_store(user["store_id"], "table:completed", {"table_id": table_id})
    return {"message": "테이블 이용이 완료되었습니다"}


@router.delete("/{table_id}")
def api_delete_table(table_id: int, session: Session = Depends(get_session), user: dict = Depends(require_admin)):
    services.delete_table(session, user["store_id"], table_id)
    return {"message": "테이블이 삭제되었습니다"}


@router.post("/groups", response_model=GroupResponse)
def api_create_group(req: GroupCreateRequest, session: Session = Depends(get_session), user: dict = Depends(require_admin)):
    group = services.create_group(session, user["store_id"], req.table_ids, req.master_table_id)
    tables = services.list_groups(session, user["store_id"])
    group_data = next((g for g in tables if g["id"] == group.id), None)
    sse_manager.broadcast_to_store(user["store_id"], "group:changed", group_data)
    return group_data


@router.post("/groups/{group_id}/complete")
def api_complete_group(group_id: int, session: Session = Depends(get_session), user: dict = Depends(require_admin)):
    completed_ids = services.complete_group(session, user["store_id"], group_id)
    for tid in completed_ids:
        sse_manager.broadcast_to_store(user["store_id"], "table:completed", {"table_id": tid})
    sse_manager.broadcast_to_store(user["store_id"], "group:changed", {"group_id": group_id, "action": "completed"})
    return {"message": f"그룹 이용 완료 (테이블 {len(completed_ids)}개)", "table_ids": completed_ids}


@router.delete("/groups/{group_id}")
def api_delete_group(group_id: int, session: Session = Depends(get_session), user: dict = Depends(require_admin)):
    services.delete_group(session, user["store_id"], group_id)
    sse_manager.broadcast_to_store(user["store_id"], "group:changed", {"group_id": group_id, "action": "deleted"})
    return {"message": "그룹이 해제되었습니다"}


@router.get("/groups", response_model=list[GroupResponse])
def api_list_groups(session: Session = Depends(get_session), user: dict = Depends(require_admin)):
    return services.list_groups(session, user["store_id"])
