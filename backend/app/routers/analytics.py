from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.user import User
from app.services.auth import get_current_user
from app.services.analytics import velocity_chart, burndown_chart, cycle_time, cumulative_flow, workload

router = APIRouter(prefix="/api/analytics", tags=["analytics"])


@router.get("/velocity/{project_id}")
async def get_velocity(
    project_id: int,
    num_sprints: int = 6,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await velocity_chart(db, project_id, num_sprints)


@router.get("/burndown/{sprint_id}")
async def get_burndown(
    sprint_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await burndown_chart(db, sprint_id)


@router.get("/cycle-time/{project_id}")
async def get_cycle_time(
    project_id: int,
    days: int = 30,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await cycle_time(db, project_id, days)


@router.get("/cumulative-flow/{project_id}")
async def get_cumulative_flow(
    project_id: int,
    days: int = 30,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await cumulative_flow(db, project_id, days)


@router.get("/workload/{project_id}")
async def get_workload(
    project_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await workload(db, project_id)
