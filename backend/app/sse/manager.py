from __future__ import annotations
import asyncio
import json
from typing import AsyncGenerator


class SSEManager:
    def __init__(self):
        self._connections: dict[str, dict] = {}
        self._counter = 0

    def _next_id(self) -> str:
        self._counter += 1
        return f"conn-{self._counter}"

    def connect(self, user_type: str, store_id: int, table_id: int | None = None, group_id: int | None = None) -> str:
        conn_id = self._next_id()
        self._connections[conn_id] = {
            "queue": asyncio.Queue(),
            "user_type": user_type,
            "store_id": store_id,
            "table_id": table_id,
            "group_id": group_id,
        }
        return conn_id

    def disconnect(self, conn_id: str):
        self._connections.pop(conn_id, None)

    def broadcast_to_store(self, store_id: int, event_type: str, data: dict):
        for conn in self._connections.values():
            if conn["store_id"] == store_id:
                try:
                    conn["queue"].put_nowait({"event": event_type, "data": data})
                except asyncio.QueueFull:
                    pass

    def broadcast_to_group(self, group_id: int, event_type: str, data: dict):
        for conn in self._connections.values():
            if conn.get("group_id") == group_id and conn["user_type"] == "table":
                try:
                    conn["queue"].put_nowait({"event": event_type, "data": data})
                except asyncio.QueueFull:
                    pass

    def broadcast_to_table(self, table_id: int, event_type: str, data: dict):
        for conn in self._connections.values():
            if conn.get("table_id") == table_id:
                try:
                    conn["queue"].put_nowait({"event": event_type, "data": data})
                except asyncio.QueueFull:
                    pass

    async def event_stream(self, conn_id: str) -> AsyncGenerator[str, None]:
        conn = self._connections.get(conn_id)
        if not conn:
            return
        try:
            while True:
                try:
                    message = await asyncio.wait_for(conn["queue"].get(), timeout=30)
                    yield f"event: {message['event']}\ndata: {json.dumps(message['data'], default=str)}\n\n"
                except asyncio.TimeoutError:
                    yield ": heartbeat\n\n"
        except asyncio.CancelledError:
            pass
        finally:
            self.disconnect(conn_id)


sse_manager = SSEManager()
