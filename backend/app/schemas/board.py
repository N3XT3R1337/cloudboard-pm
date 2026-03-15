from datetime import datetime
from typing import Optional, List, Any

from pydantic import BaseModel


class ColumnConfig(BaseModel):
    name: str
    status_mapping: List[str]
    wip_limit: Optional[int] = None
    order: int


class BoardBase(BaseModel):
    name: str
    board_type: str = "kanban"


class BoardCreate(BoardBase):
    project_id: int
    columns: Optional[List[ColumnConfig]] = None


class BoardUpdate(BaseModel):
    name: Optional[str] = None
    board_type: Optional[str] = None


class BoardColumnsUpdate(BaseModel):
    columns: List[ColumnConfig]


class BoardResponse(BoardBase):
    id: int
    project_id: int
    columns: Optional[Any] = None
    created_at: datetime

    class Config:
        from_attributes = True
