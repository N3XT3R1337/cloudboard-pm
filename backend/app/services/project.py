from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status

from app.models.project import Project
from app.models.issue import Issue, IssueStatus
from app.models.sprint import Sprint, SprintStatus
from app.models.team import TeamMember
from app.schemas.project import ProjectCreate, ProjectUpdate, ProjectStats


async def create_project(db: AsyncSession, project_data: ProjectCreate) -> Project:
    existing = await db.execute(select(Project).where(Project.key == project_data.key))
    if existing.scalar_one_or_none():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Project key already exists")

    project = Project(
        name=project_data.name,
        key=project_data.key.upper(),
        description=project_data.description,
        team_id=project_data.team_id,
        lead_id=project_data.lead_id,
        default_assignee_id=project_data.default_assignee_id,
    )
    db.add(project)
    await db.flush()
    await db.refresh(project)
    return project


async def get_projects(db: AsyncSession, team_id: int | None = None, skip: int = 0, limit: int = 100) -> list[Project]:
    query = select(Project)
    if team_id:
        query = query.where(Project.team_id == team_id)
    query = query.offset(skip).limit(limit)
    result = await db.execute(query)
    return list(result.scalars().all())


async def get_project_by_id(db: AsyncSession, project_id: int) -> Project:
    result = await db.execute(select(Project).where(Project.id == project_id))
    project = result.scalar_one_or_none()
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
    return project


async def update_project(db: AsyncSession, project_id: int, project_data: ProjectUpdate) -> Project:
    project = await get_project_by_id(db, project_id)
    update_dict = project_data.model_dump(exclude_unset=True)
    for key, value in update_dict.items():
        setattr(project, key, value)
    await db.flush()
    await db.refresh(project)
    return project


async def delete_project(db: AsyncSession, project_id: int) -> None:
    project = await get_project_by_id(db, project_id)
    await db.delete(project)
    await db.flush()


async def get_project_stats(db: AsyncSession, project_id: int) -> ProjectStats:
    await get_project_by_id(db, project_id)

    total_result = await db.execute(
        select(func.count(Issue.id)).where(Issue.project_id == project_id)
    )
    total_issues = total_result.scalar() or 0

    open_result = await db.execute(
        select(func.count(Issue.id)).where(
            Issue.project_id == project_id,
            Issue.status.notin_([IssueStatus.DONE, IssueStatus.CANCELLED]),
        )
    )
    open_issues = open_result.scalar() or 0

    closed_result = await db.execute(
        select(func.count(Issue.id)).where(
            Issue.project_id == project_id,
            Issue.status.in_([IssueStatus.DONE, IssueStatus.CANCELLED]),
        )
    )
    closed_issues = closed_result.scalar() or 0

    total_sp_result = await db.execute(
        select(func.coalesce(func.sum(Issue.story_points), 0)).where(Issue.project_id == project_id)
    )
    total_story_points = total_sp_result.scalar() or 0

    completed_sp_result = await db.execute(
        select(func.coalesce(func.sum(Issue.story_points), 0)).where(
            Issue.project_id == project_id,
            Issue.status == IssueStatus.DONE,
        )
    )
    completed_story_points = completed_sp_result.scalar() or 0

    sprint_result = await db.execute(
        select(func.count(Sprint.id)).where(
            Sprint.project_id == project_id,
            Sprint.status == SprintStatus.ACTIVE,
        )
    )
    active_sprints = sprint_result.scalar() or 0

    project_obj = await get_project_by_id(db, project_id)
    member_result = await db.execute(
        select(func.count(TeamMember.user_id)).where(TeamMember.team_id == project_obj.team_id)
    )
    team_members = member_result.scalar() or 0

    return ProjectStats(
        total_issues=total_issues,
        open_issues=open_issues,
        closed_issues=closed_issues,
        total_story_points=total_story_points,
        completed_story_points=completed_story_points,
        active_sprints=active_sprints,
        team_members=team_members,
    )


async def get_next_issue_key(db: AsyncSession, project_id: int) -> str:
    project = await get_project_by_id(db, project_id)
    project.issue_counter += 1
    key = f"{project.key}-{project.issue_counter}"
    await db.flush()
    return key
