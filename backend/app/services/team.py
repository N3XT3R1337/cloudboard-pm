from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status

from app.models.team import Team, TeamMember, TeamRole
from app.schemas.team import TeamCreate, TeamUpdate, TeamMemberAdd


async def create_team(db: AsyncSession, team_data: TeamCreate, owner_id: int) -> Team:
    existing = await db.execute(select(Team).where(Team.slug == team_data.slug))
    if existing.scalar_one_or_none():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Team slug already exists")

    team = Team(
        name=team_data.name,
        slug=team_data.slug,
        description=team_data.description,
        owner_id=owner_id,
    )
    db.add(team)
    await db.flush()

    member = TeamMember(team_id=team.id, user_id=owner_id, role=TeamRole.OWNER)
    db.add(member)
    await db.flush()
    return await get_team_by_id(db, team.id)


async def get_teams(db: AsyncSession, user_id: int) -> list[Team]:
    result = await db.execute(
        select(Team)
        .join(TeamMember, TeamMember.team_id == Team.id)
        .where(TeamMember.user_id == user_id)
        .options(selectinload(Team.members).selectinload(TeamMember.user))
    )
    return list(result.scalars().unique().all())


async def get_team_by_id(db: AsyncSession, team_id: int) -> Team:
    result = await db.execute(
        select(Team)
        .where(Team.id == team_id)
        .options(selectinload(Team.members).selectinload(TeamMember.user))
    )
    team = result.scalar_one_or_none()
    if not team:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Team not found")
    return team


async def update_team(db: AsyncSession, team_id: int, team_data: TeamUpdate) -> Team:
    team = await get_team_by_id(db, team_id)
    update_dict = team_data.model_dump(exclude_unset=True)
    for key, value in update_dict.items():
        setattr(team, key, value)
    await db.flush()
    return await get_team_by_id(db, team_id)


async def delete_team(db: AsyncSession, team_id: int) -> None:
    team = await get_team_by_id(db, team_id)
    await db.delete(team)
    await db.flush()


async def add_team_member(db: AsyncSession, team_id: int, member_data: TeamMemberAdd) -> TeamMember:
    await get_team_by_id(db, team_id)
    existing = await db.execute(
        select(TeamMember).where(
            TeamMember.team_id == team_id,
            TeamMember.user_id == member_data.user_id,
        )
    )
    if existing.scalar_one_or_none():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User already a member")

    member = TeamMember(
        team_id=team_id,
        user_id=member_data.user_id,
        role=TeamRole(member_data.role),
    )
    db.add(member)
    await db.flush()
    result = await db.execute(
        select(TeamMember)
        .where(TeamMember.team_id == team_id, TeamMember.user_id == member_data.user_id)
        .options(selectinload(TeamMember.user))
    )
    return result.scalar_one()


async def remove_team_member(db: AsyncSession, team_id: int, user_id: int) -> None:
    result = await db.execute(
        select(TeamMember).where(
            TeamMember.team_id == team_id,
            TeamMember.user_id == user_id,
        )
    )
    member = result.scalar_one_or_none()
    if not member:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Member not found")
    await db.delete(member)
    await db.flush()
