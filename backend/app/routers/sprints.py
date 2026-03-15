from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.user import User
from app.schemas.sprint import SprintCreate, SprintUpdate, SprintResponse
from app.schemas.issue import IssueResponse
from app.services.auth import get_current_user
from app.services.sprint import (
    create_sprint, get_sprints, get_sprint_by_id, update_sprint,
    delete_sprint, start_sprint, complete_sprint, get_sprint_issues,
)

router = APIRouter(prefix="/api/sprints", tags=["sprints"])


@router.post("", response_model=SprintResponse, status_code=status.HTTP_201_CREATED)
async def create_sprint_endpoint(
    sprint_data: SprintCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await create_sprint(db, sprint_data)


@router.get("", response_model=list[SprintResponse])
async def list_sprints(
    project_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_sprints(db, project_id)


@router.get("/{sprint_id}", response_model=SprintResponse)
async def get_sprint(
    sprint_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_sprint_by_id(db, sprint_id)


@router.put("/{sprint_id}", response_model=SprintResponse)
async def update_sprint_endpoint(
    sprint_id: int,
    sprint_data: SprintUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await update_sprint(db, sprint_id, sprint_data)


@router.delete("/{sprint_id}", status_code=204)
async def delete_sprint_endpoint(
    sprint_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    await delete_sprint(db, sprint_id)


@router.post("/{sprint_id}/start", response_model=SprintResponse)
async def start_sprint_endpoint(
    sprint_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await start_sprint(db, sprint_id)


@router.post("/{sprint_id}/complete", response_model=SprintResponse)
async def complete_sprint_endpoint(
    sprint_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await complete_sprint(db, sprint_id)


@router.get("/{sprint_id}/issues", response_model=list[IssueResponse])
async def get_sprint_issues_endpoint(
    sprint_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_sprint_issues(db, sprint_id)
