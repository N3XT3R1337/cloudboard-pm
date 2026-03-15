from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.user import User
from app.schemas.epic import EpicCreate, EpicUpdate, EpicResponse
from app.schemas.issue import IssueResponse
from app.services.auth import get_current_user
from app.services.epic import create_epic, get_epics, get_epic_by_id, update_epic, delete_epic, get_epic_issues

router = APIRouter(prefix="/api/epics", tags=["epics"])


@router.post("", response_model=EpicResponse, status_code=status.HTTP_201_CREATED)
async def create_epic_endpoint(
    epic_data: EpicCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await create_epic(db, epic_data)


@router.get("", response_model=list[EpicResponse])
async def list_epics(
    project_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_epics(db, project_id)


@router.get("/{epic_id}", response_model=EpicResponse)
async def get_epic(
    epic_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_epic_by_id(db, epic_id)


@router.put("/{epic_id}", response_model=EpicResponse)
async def update_epic_endpoint(
    epic_id: int,
    epic_data: EpicUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await update_epic(db, epic_id, epic_data)


@router.delete("/{epic_id}", status_code=204)
async def delete_epic_endpoint(
    epic_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    await delete_epic(db, epic_id)


@router.get("/{epic_id}/issues", response_model=list[IssueResponse])
async def get_epic_issues_endpoint(
    epic_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_epic_issues(db, epic_id)
