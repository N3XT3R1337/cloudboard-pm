from datetime import datetime, date
from typing import Optional

from pydantic import BaseModel


class SprintBase(BaseModel):
    name: str
    goal: Optional[str] = None


class SprintCreate(SprintBase):
    project_id: int
    start_date: Optional[date] = None
    end_date: Optional[date] = None


class SprintUpdate(BaseModel):
    name: Optional[str] = None
    goal: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None


class SprintResponse(SprintBase):
    id: int
    project_id: int
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
