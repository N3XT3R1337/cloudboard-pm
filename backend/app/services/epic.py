from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status

from app.models.epic import Epic
from app.models.issue import Issue
from app.models.project import Project
from app.schemas.epic import EpicCreate, EpicUpdate


async def create_epic(db: AsyncSession, epic_data: EpicCreate) -> Epic:
    project_result = await db.execute(select(Project).where(Project.id == epic_data.project_id))
    project = project_result.scalar_one_or_none()
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")

    count_result = await db.execute(
        select(Epic).where(Epic.project_id == epic_data.project_id)
    )
    existing = list(count_result.scalars().all())
    key = f"{project.key}-E{len(existing) + 1}"

    epic = Epic(
        name=epic_data.name,
        key=key,
        description=epic_data.description,
        project_id=epic_data.project_id,
        priority=epic_data.priority,
        start_date=epic_data.start_date,
        target_date=epic_data.target_date,
        color=epic_data.color,
    )
    db.add(epic)
    await db.flush()
    await db.refresh(epic)
    return epic


async def get_epics(db: AsyncSession, project_id: int) -> list[Epic]:
    result = await db.execute(
        select(Epic).where(Epic.project_id == project_id).order_by(Epic.created_at.desc())
    )
    return list(result.scalars().all())


async def get_epic_by_id(db: AsyncSession, epic_id: int) -> Epic:
    result = await db.execute(select(Epic).where(Epic.id == epic_id))
    epic = result.scalar_one_or_none()
    if not epic:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Epic not found")
    return epic


async def update_epic(db: AsyncSession, epic_id: int, epic_data: EpicUpdate) -> Epic:
    epic = await get_epic_by_id(db, epic_id)
    update_dict = epic_data.model_dump(exclude_unset=True)
    for key, value in update_dict.items():
        setattr(epic, key, value)
    await db.flush()
    await db.refresh(epic)
    return epic


async def delete_epic(db: AsyncSession, epic_id: int) -> None:
    epic = await get_epic_by_id(db, epic_id)
    await db.delete(epic)
    await db.flush()


async def get_epic_issues(db: AsyncSession, epic_id: int) -> list[Issue]:
    await get_epic_by_id(db, epic_id)
    result = await db.execute(
        select(Issue).where(Issue.epic_id == epic_id).order_by(Issue.position)
    )
    return list(result.scalars().all())
