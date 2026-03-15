import json
from typing import Dict, Set

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

router = APIRouter()


class BoardConnectionManager:
    def __init__(self):
        self.active_connections: Dict[int, Set[WebSocket]] = {}

    async def connect(self, websocket: WebSocket, board_id: int):
        await websocket.accept()
        if board_id not in self.active_connections:
            self.active_connections[board_id] = set()
        self.active_connections[board_id].add(websocket)

    def disconnect(self, websocket: WebSocket, board_id: int):
        if board_id in self.active_connections:
            self.active_connections[board_id].discard(websocket)
            if not self.active_connections[board_id]:
                del self.active_connections[board_id]

    async def broadcast(self, board_id: int, message: dict, exclude: WebSocket | None = None):
        if board_id in self.active_connections:
            for connection in self.active_connections[board_id].copy():
                if connection != exclude:
                    try:
                        await connection.send_json(message)
                    except Exception:
                        self.active_connections[board_id].discard(connection)


manager = BoardConnectionManager()


@router.websocket("/ws/board/{board_id}")
async def board_websocket(websocket: WebSocket, board_id: int):
    await manager.connect(websocket, board_id)
    try:
        while True:
            data = await websocket.receive_text()
            try:
                message = json.loads(data)
                message["board_id"] = board_id
                await manager.broadcast(board_id, message, exclude=websocket)
            except json.JSONDecodeError:
                await websocket.send_json({"error": "Invalid JSON"})
    except WebSocketDisconnect:
        manager.disconnect(websocket, board_id)
