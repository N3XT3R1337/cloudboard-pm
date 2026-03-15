from datetime import datetime
from typing import Optional, List

from pydantic import BaseModel

from app.schemas.user import UserResponse


class TeamBase(BaseModel):
    name: str
    description: Optional[str] = None


class TeamCreate(TeamBase):
    slug: str


class TeamUpdate(BaseModel):
    name: Optional[str] = None
    slug: Optional[str] = None
    description: Optional[str] = None


class TeamMemberAdd(BaseModel):
    user_id: int
    role: str = "member"


class TeamMemberResponse(BaseModel):
    user_id: int
    team_id: int
    role: str
    joined_at: datetime
    user: Optional[UserResponse] = None

    class Config:
        from_attributes = True


class TeamResponse(TeamBase):
    id: int
    slug: str
    owner_id: int
    created_at: datetime
    updated_at: datetime
    members: Optional[List[TeamMemberResponse]] = None

    class Config:
        from_attributes = True
