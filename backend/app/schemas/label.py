from datetime import datetime
from typing import Optional, List

from pydantic import BaseModel


class LabelBase(BaseModel):
    name: str
    color: str = "#6366f1"


class LabelCreate(LabelBase):
    project_id: int


class LabelUpdate(BaseModel):
    name: Optional[str] = None
    color: Optional[str] = None


class LabelResponse(LabelBase):
    id: int
    project_id: int
    created_at: datetime

    class Config:
        from_attributes = True


class IssueLabelUpdate(BaseModel):
    label_ids: List[int]
