from datetime import date

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status

from app.models.sprint import Sprint, SprintStatus
from app.models.issue import Issue
from app.schemas.sprint import SprintCreate, SprintUpdate


async def create_sprint(db: AsyncSession, sprint_data: SprintCreate) -> Sprint:
    sprint = Sprint(
        name=sprint_data.name,
        project_id=sprint_data.project_id,
        goal=sprint_data.goal,
        start_date=sprint_data.start_date,
        end_date=sprint_data.end_date,
    )
    db.add(sprint)
    await db.flush()
    await db.refresh(sprint)
    return sprint


async def get_sprints(db: AsyncSession, project_id: int) -> list[Sprint]:
    result = await db.execute(
        select(Sprint).where(Sprint.project_id == project_id).order_by(Sprint.created_at.desc())
    )
    return list(result.scalars().all())


async def get_sprint_by_id(db: AsyncSession, sprint_id: int) -> Sprint:
    result = await db.execute(select(Sprint).where(Sprint.id == sprint_id))
    sprint = result.scalar_one_or_none()
    if not sprint:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sprint not found")
    return sprint


async def update_sprint(db: AsyncSession, sprint_id: int, sprint_data: SprintUpdate) -> Sprint:
    sprint = await get_sprint_by_id(db, sprint_id)
    update_dict = sprint_data.model_dump(exclude_unset=True)
    for key, value in update_dict.items():
        setattr(sprint, key, value)
    await db.flush()
    await db.refresh(sprint)
    return sprint


async def delete_sprint(db: AsyncSession, sprint_id: int) -> None:
    sprint = await get_sprint_by_id(db, sprint_id)
    await db.delete(sprint)
    await db.flush()


async def start_sprint(db: AsyncSession, sprint_id: int) -> Sprint:
    sprint = await get_sprint_by_id(db, sprint_id)
    if sprint.status != SprintStatus.PLANNING:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only planning sprints can be started",
        )

    active_result = await db.execute(
        select(Sprint).where(
            Sprint.project_id == sprint.project_id,
            Sprint.status == SprintStatus.ACTIVE,
        )
    )
    if active_result.scalar_one_or_none():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Another sprint is already active in this project",
        )

    sprint.status = SprintStatus.ACTIVE
    if not sprint.start_date:
        sprint.start_date = date.today()
    await db.flush()
    await db.refresh(sprint)
    return sprint


async def complete_sprint(db: AsyncSession, sprint_id: int) -> Sprint:
    sprint = await get_sprint_by_id(db, sprint_id)
    if sprint.status != SprintStatus.ACTIVE:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only active sprints can be completed",
        )
    sprint.status = SprintStatus.COMPLETED
    if not sprint.end_date:
        sprint.end_date = date.today()
    await db.flush()
    await db.refresh(sprint)
    return sprint


async def get_sprint_issues(db: AsyncSession, sprint_id: int) -> list[Issue]:
    await get_sprint_by_id(db, sprint_id)
    result = await db.execute(
        select(Issue).where(Issue.sprint_id == sprint_id).order_by(Issue.position)
    )
    return list(result.scalars().all())
