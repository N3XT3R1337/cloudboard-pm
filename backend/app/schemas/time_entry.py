from datetime import datetime, date
from typing import Optional

from pydantic import BaseModel


class TimeEntryBase(BaseModel):
    description: Optional[str] = None
    time_spent: int
    date_logged: date


class TimeEntryCreate(TimeEntryBase):
    issue_id: int


class TimeEntryUpdate(BaseModel):
    description: Optional[str] = None
    time_spent: Optional[int] = None
    date_logged: Optional[date] = None


class TimeEntryResponse(TimeEntryBase):
    id: int
    issue_id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True
