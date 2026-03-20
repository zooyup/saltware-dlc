from fastapi import APIRouter, Query
from fastapi.responses import StreamingResponse
from app.auth.services import decode_token
from app.sse.manager import sse_manager

router = APIRouter()


@router.get("/connect")
async def sse_connect(token: str = Query()):
    payload = decode_token(token)
    if not payload:
        return StreamingResponse(
            iter(["event: error\ndata: {\"detail\": \"invalid token\"}\n\n"]),
            media_type="text/event-stream",
        )

    role = payload.get("role")
    store_id = payload.get("store_id")
    table_id = payload.get("table_id")
    group_id = payload.get("group_id")

    conn_id = sse_manager.connect(
        user_type=role,
        store_id=store_id,
        table_id=table_id,
        group_id=group_id,
    )

    return StreamingResponse(
        sse_manager.event_stream(conn_id),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )
