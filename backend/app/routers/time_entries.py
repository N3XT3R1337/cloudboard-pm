from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.user import User
from app.schemas.time_entry import TimeEntryCreate, TimeEntryUpdate, TimeEntryResponse
from app.services.auth import get_current_user
from app.services.time_entry import create_time_entry, get_time_entries, get_time_entry_by_id, update_time_entry, delete_time_entry

router = APIRouter(tags=["time-entries"])


@router.post("/api/time-entries", response_model=TimeEntryResponse, status_code=status.HTTP_201_CREATED)
async def create_entry(
    entry_data: TimeEntryCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await create_time_entry(db, entry_data, current_user.id)


@router.get("/api/time-entries", response_model=list[TimeEntryResponse])
async def list_entries(
    issue_id: int | None = None,
    user_id: int | None = None,
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_time_entries(db, issue_id, user_id, skip, limit)


@router.get("/api/time-entries/{entry_id}", response_model=TimeEntryResponse)
async def get_entry(
    entry_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_time_entry_by_id(db, entry_id)


@router.put("/api/time-entries/{entry_id}", response_model=TimeEntryResponse)
async def update_entry(
    entry_id: int,
    entry_data: TimeEntryUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await update_time_entry(db, entry_id, entry_data, current_user.id)


@router.delete("/api/time-entries/{entry_id}", status_code=204)
async def delete_entry(
    entry_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    await delete_time_entry(db, entry_id, current_user.id)


@router.get("/api/issues/{issue_id}/time-entries", response_model=list[TimeEntryResponse])
async def list_issue_entries(
    issue_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_time_entries(db, issue_id=issue_id)
