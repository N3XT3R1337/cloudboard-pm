from datetime import datetime, date
from typing import Optional

from pydantic import BaseModel


class EpicBase(BaseModel):
    name: str
    description: Optional[str] = None


class EpicCreate(EpicBase):
    project_id: int
    priority: str = "medium"
    start_date: Optional[date] = None
    target_date: Optional[date] = None
    color: Optional[str] = None


class EpicUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[str] = None
    start_date: Optional[date] = None
    target_date: Optional[date] = None
    color: Optional[str] = None


class EpicResponse(EpicBase):
    id: int
    key: str
    project_id: int
    status: str
    priority: str
    start_date: Optional[date] = None
    target_date: Optional[date] = None
    color: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
