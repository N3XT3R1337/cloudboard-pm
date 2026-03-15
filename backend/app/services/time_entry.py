from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status

from app.models.time_entry import TimeEntry
from app.models.issue import Issue
from app.models.activity import Activity, ActivityAction
from app.schemas.time_entry import TimeEntryCreate, TimeEntryUpdate


async def create_time_entry(db: AsyncSession, entry_data: TimeEntryCreate, user_id: int) -> TimeEntry:
    issue_result = await db.execute(select(Issue).where(Issue.id == entry_data.issue_id))
    issue = issue_result.scalar_one_or_none()
    if not issue:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found")

    entry = TimeEntry(
        issue_id=entry_data.issue_id,
        user_id=user_id,
        description=entry_data.description,
        time_spent=entry_data.time_spent,
        date_logged=entry_data.date_logged,
    )
    db.add(entry)

    issue.time_spent = (issue.time_spent or 0) + entry_data.time_spent

    activity = Activity(
        issue_id=entry_data.issue_id,
        user_id=user_id,
        action=ActivityAction.TIME_LOGGED,
        new_value=f"{entry_data.time_spent} minutes",
    )
    db.add(activity)
    await db.flush()
    await db.refresh(entry)
    return entry


async def get_time_entries(
    db: AsyncSession,
    issue_id: int | None = None,
    user_id: int | None = None,
    skip: int = 0,
    limit: int = 100,
) -> list[TimeEntry]:
    query = select(TimeEntry)
    if issue_id:
        query = query.where(TimeEntry.issue_id == issue_id)
    if user_id:
        query = query.where(TimeEntry.user_id == user_id)
    query = query.order_by(TimeEntry.date_logged.desc()).offset(skip).limit(limit)
    result = await db.execute(query)
    return list(result.scalars().all())


async def get_time_entry_by_id(db: AsyncSession, entry_id: int) -> TimeEntry:
    result = await db.execute(select(TimeEntry).where(TimeEntry.id == entry_id))
    entry = result.scalar_one_or_none()
    if not entry:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Time entry not found")
    return entry


async def update_time_entry(db: AsyncSession, entry_id: int, entry_data: TimeEntryUpdate, user_id: int) -> TimeEntry:
    entry = await get_time_entry_by_id(db, entry_id)
    if entry.user_id != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized")

    if entry_data.time_spent is not None:
        issue_result = await db.execute(select(Issue).where(Issue.id == entry.issue_id))
        issue = issue_result.scalar_one_or_none()
        if issue:
            issue.time_spent = (issue.time_spent or 0) - entry.time_spent + entry_data.time_spent

    update_dict = entry_data.model_dump(exclude_unset=True)
    for key, value in update_dict.items():
        setattr(entry, key, value)
    await db.flush()
    await db.refresh(entry)
    return entry


async def delete_time_entry(db: AsyncSession, entry_id: int, user_id: int) -> None:
    entry = await get_time_entry_by_id(db, entry_id)
    if entry.user_id != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized")

    issue_result = await db.execute(select(Issue).where(Issue.id == entry.issue_id))
    issue = issue_result.scalar_one_or_none()
    if issue:
        issue.time_spent = max(0, (issue.time_spent or 0) - entry.time_spent)

    await db.delete(entry)
    await db.flush()
