from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.activity import Activity


async def get_user_activity(db: AsyncSession, user_id: int, limit: int = 50) -> list[Activity]:
    result = await db.execute(
        select(Activity)
        .where(Activity.user_id == user_id)
        .options(selectinload(Activity.user))
        .order_by(Activity.created_at.desc())
        .limit(limit)
    )
    return list(result.scalars().all())


async def get_issue_activity(db: AsyncSession, issue_id: int) -> list[Activity]:
    result = await db.execute(
        select(Activity)
        .where(Activity.issue_id == issue_id)
        .options(selectinload(Activity.user))
        .order_by(Activity.created_at.desc())
    )
    return list(result.scalars().all())
