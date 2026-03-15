from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class ProjectBase(BaseModel):
    name: str
    key: str
    description: Optional[str] = None


class ProjectCreate(ProjectBase):
    team_id: int
    lead_id: Optional[int] = None
    default_assignee_id: Optional[int] = None


class ProjectUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    lead_id: Optional[int] = None
    default_assignee_id: Optional[int] = None
    status: Optional[str] = None


class ProjectResponse(ProjectBase):
    id: int
    team_id: int
    lead_id: Optional[int] = None
    default_assignee_id: Optional[int] = None
    status: str
    issue_counter: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ProjectStats(BaseModel):
    total_issues: int
    open_issues: int
    closed_issues: int
    total_story_points: int
    completed_story_points: int
    active_sprints: int
    team_members: int
