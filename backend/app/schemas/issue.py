from datetime import datetime, date
from typing import Optional, List

from pydantic import BaseModel

from app.schemas.user import UserResponse


class IssueBase(BaseModel):
    title: str
    description: Optional[str] = None
    issue_type: str = "task"
    priority: str = "medium"


class IssueCreate(IssueBase):
    project_id: int
    board_id: Optional[int] = None
    sprint_id: Optional[int] = None
    epic_id: Optional[int] = None
    parent_id: Optional[int] = None
    assignee_id: Optional[int] = None
    story_points: Optional[int] = None
    original_estimate: Optional[float] = None
    due_date: Optional[date] = None
    label_ids: Optional[List[int]] = None


class IssueUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    issue_type: Optional[str] = None
    priority: Optional[str] = None
    story_points: Optional[int] = None
    original_estimate: Optional[float] = None
    board_id: Optional[int] = None
    sprint_id: Optional[int] = None
    epic_id: Optional[int] = None
    assignee_id: Optional[int] = None
    due_date: Optional[date] = None
    position: Optional[int] = None


class IssueStatusUpdate(BaseModel):
    status: str


class IssueAssignUpdate(BaseModel):
    assignee_id: Optional[int] = None


class IssueMoveUpdate(BaseModel):
    sprint_id: Optional[int] = None
    board_id: Optional[int] = None
    position: Optional[int] = None
    status: Optional[str] = None


class IssueLinkCreate(BaseModel):
    target_issue_id: int
    link_type: str


class IssueLinkResponse(BaseModel):
    id: int
    source_issue_id: int
    target_issue_id: int
    link_type: str
    created_at: datetime

    class Config:
        from_attributes = True


class IssueResponse(IssueBase):
    id: int
    key: str
    status: str
    story_points: Optional[int] = None
    original_estimate: Optional[float] = None
    time_spent: Optional[float] = None
    project_id: int
    board_id: Optional[int] = None
    sprint_id: Optional[int] = None
    epic_id: Optional[int] = None
    parent_id: Optional[int] = None
    assignee_id: Optional[int] = None
    reporter_id: int
    position: int
    due_date: Optional[date] = None
    created_at: datetime
    updated_at: datetime
    assignee: Optional[UserResponse] = None
    reporter: Optional[UserResponse] = None

    class Config:
        from_attributes = True


class IssueListResponse(BaseModel):
    items: List[IssueResponse]
    total: int
    page: int
    page_size: int
