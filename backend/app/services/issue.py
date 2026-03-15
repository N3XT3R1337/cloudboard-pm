from sqlalchemy import select, func
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status

from app.models.issue import Issue, IssueStatus
from app.models.issue_link import IssueLink
from app.models.label import IssueLabel
from app.models.activity import Activity, ActivityAction
from app.schemas.issue import IssueCreate, IssueUpdate, IssueStatusUpdate, IssueAssignUpdate, IssueMoveUpdate, IssueLinkCreate
from app.services.project import get_next_issue_key
from app.services.workflow import validate_transition


async def create_issue(db: AsyncSession, issue_data: IssueCreate, reporter_id: int) -> Issue:
    key = await get_next_issue_key(db, issue_data.project_id)

    issue = Issue(
        key=key,
        title=issue_data.title,
        description=issue_data.description,
        issue_type=issue_data.issue_type,
        priority=issue_data.priority,
        project_id=issue_data.project_id,
        board_id=issue_data.board_id,
        sprint_id=issue_data.sprint_id,
        epic_id=issue_data.epic_id,
        parent_id=issue_data.parent_id,
        assignee_id=issue_data.assignee_id,
        reporter_id=reporter_id,
        story_points=issue_data.story_points,
        original_estimate=issue_data.original_estimate,
        due_date=issue_data.due_date,
    )
    db.add(issue)
    await db.flush()

    if issue_data.label_ids:
        for label_id in issue_data.label_ids:
            db.add(IssueLabel(issue_id=issue.id, label_id=label_id))
        await db.flush()

    activity = Activity(
        issue_id=issue.id,
        user_id=reporter_id,
        action=ActivityAction.CREATED,
    )
    db.add(activity)
    await db.flush()
    return await get_issue_by_id(db, issue.id)


async def get_issues(
    db: AsyncSession,
    project_id: int | None = None,
    sprint_id: int | None = None,
    board_id: int | None = None,
    assignee_id: int | None = None,
    status_filter: str | None = None,
    issue_type: str | None = None,
    priority: str | None = None,
    page: int = 1,
    page_size: int = 50,
) -> tuple[list[Issue], int]:
    query = select(Issue).options(
        selectinload(Issue.assignee),
        selectinload(Issue.reporter),
    )
    count_query = select(func.count(Issue.id))

    if project_id:
        query = query.where(Issue.project_id == project_id)
        count_query = count_query.where(Issue.project_id == project_id)
    if sprint_id:
        query = query.where(Issue.sprint_id == sprint_id)
        count_query = count_query.where(Issue.sprint_id == sprint_id)
    if board_id:
        query = query.where(Issue.board_id == board_id)
        count_query = count_query.where(Issue.board_id == board_id)
    if assignee_id:
        query = query.where(Issue.assignee_id == assignee_id)
        count_query = count_query.where(Issue.assignee_id == assignee_id)
    if status_filter:
        query = query.where(Issue.status == status_filter)
        count_query = count_query.where(Issue.status == status_filter)
    if issue_type:
        query = query.where(Issue.issue_type == issue_type)
        count_query = count_query.where(Issue.issue_type == issue_type)
    if priority:
        query = query.where(Issue.priority == priority)
        count_query = count_query.where(Issue.priority == priority)

    total_result = await db.execute(count_query)
    total = total_result.scalar() or 0

    query = query.order_by(Issue.position, Issue.created_at.desc())
    query = query.offset((page - 1) * page_size).limit(page_size)

    result = await db.execute(query)
    issues = list(result.scalars().unique().all())
    return issues, total


async def get_issue_by_id(db: AsyncSession, issue_id: int) -> Issue:
    result = await db.execute(
        select(Issue)
        .where(Issue.id == issue_id)
        .options(
            selectinload(Issue.assignee),
            selectinload(Issue.reporter),
        )
    )
    issue = result.scalar_one_or_none()
    if not issue:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found")
    return issue


async def update_issue(db: AsyncSession, issue_id: int, issue_data: IssueUpdate, user_id: int) -> Issue:
    issue = await get_issue_by_id(db, issue_id)
    update_dict = issue_data.model_dump(exclude_unset=True)

    for key, value in update_dict.items():
        old_value = str(getattr(issue, key, None))
        setattr(issue, key, value)
        activity = Activity(
            issue_id=issue.id,
            user_id=user_id,
            action=ActivityAction.UPDATED,
            field_changed=key,
            old_value=old_value,
            new_value=str(value),
        )
        db.add(activity)

    await db.flush()
    return await get_issue_by_id(db, issue.id)


async def delete_issue(db: AsyncSession, issue_id: int) -> None:
    issue = await get_issue_by_id(db, issue_id)
    await db.delete(issue)
    await db.flush()


async def update_issue_status(db: AsyncSession, issue_id: int, status_data: IssueStatusUpdate, user_id: int) -> Issue:
    issue = await get_issue_by_id(db, issue_id)
    validate_transition(issue.status.value if hasattr(issue.status, 'value') else issue.status, status_data.status)

    old_status = issue.status.value if hasattr(issue.status, 'value') else str(issue.status)
    issue.status = status_data.status

    activity = Activity(
        issue_id=issue.id,
        user_id=user_id,
        action=ActivityAction.STATUS_CHANGED,
        field_changed="status",
        old_value=old_status,
        new_value=status_data.status,
    )
    db.add(activity)
    await db.flush()
    return await get_issue_by_id(db, issue.id)


async def assign_issue(db: AsyncSession, issue_id: int, assign_data: IssueAssignUpdate, user_id: int) -> Issue:
    issue = await get_issue_by_id(db, issue_id)
    old_assignee = str(issue.assignee_id)
    issue.assignee_id = assign_data.assignee_id

    activity = Activity(
        issue_id=issue.id,
        user_id=user_id,
        action=ActivityAction.ASSIGNED,
        field_changed="assignee_id",
        old_value=old_assignee,
        new_value=str(assign_data.assignee_id),
    )
    db.add(activity)
    await db.flush()
    return await get_issue_by_id(db, issue.id)


async def move_issue(db: AsyncSession, issue_id: int, move_data: IssueMoveUpdate, user_id: int) -> Issue:
    issue = await get_issue_by_id(db, issue_id)

    if move_data.sprint_id is not None:
        old_val = str(issue.sprint_id)
        issue.sprint_id = move_data.sprint_id
        db.add(Activity(
            issue_id=issue.id, user_id=user_id,
            action=ActivityAction.SPRINT_CHANGED,
            field_changed="sprint_id", old_value=old_val, new_value=str(move_data.sprint_id),
        ))

    if move_data.board_id is not None:
        issue.board_id = move_data.board_id

    if move_data.position is not None:
        issue.position = move_data.position

    if move_data.status is not None:
        validate_transition(issue.status.value if hasattr(issue.status, 'value') else issue.status, move_data.status)
        old_status = issue.status.value if hasattr(issue.status, 'value') else str(issue.status)
        issue.status = move_data.status
        db.add(Activity(
            issue_id=issue.id, user_id=user_id,
            action=ActivityAction.STATUS_CHANGED,
            field_changed="status", old_value=old_status, new_value=move_data.status,
        ))

    await db.flush()
    return await get_issue_by_id(db, issue.id)


async def create_issue_link(db: AsyncSession, issue_id: int, link_data: IssueLinkCreate, user_id: int) -> IssueLink:
    await get_issue_by_id(db, issue_id)
    await get_issue_by_id(db, link_data.target_issue_id)

    link = IssueLink(
        source_issue_id=issue_id,
        target_issue_id=link_data.target_issue_id,
        link_type=link_data.link_type,
    )
    db.add(link)

    activity = Activity(
        issue_id=issue_id,
        user_id=user_id,
        action=ActivityAction.LINKED,
        field_changed="link",
        new_value=f"{link_data.link_type} -> #{link_data.target_issue_id}",
    )
    db.add(activity)
    await db.flush()
    await db.refresh(link)
    return link


async def get_issue_links(db: AsyncSession, issue_id: int) -> list[IssueLink]:
    result = await db.execute(
        select(IssueLink).where(
            (IssueLink.source_issue_id == issue_id) | (IssueLink.target_issue_id == issue_id)
        )
    )
    return list(result.scalars().all())


async def get_subtasks(db: AsyncSession, issue_id: int) -> list[Issue]:
    result = await db.execute(
        select(Issue).where(Issue.parent_id == issue_id).order_by(Issue.position)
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
