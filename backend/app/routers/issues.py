from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.user import User
from app.schemas.issue import (
    IssueCreate, IssueUpdate, IssueResponse, IssueListResponse,
    IssueStatusUpdate, IssueAssignUpdate, IssueMoveUpdate,
    IssueLinkCreate, IssueLinkResponse,
)
from app.schemas.activity import ActivityResponse
from app.services.auth import get_current_user
from app.services.issue import (
    create_issue, get_issues, get_issue_by_id, update_issue,
    delete_issue, update_issue_status, assign_issue, move_issue,
    create_issue_link, get_issue_links, get_subtasks, get_issue_activity,
)

router = APIRouter(prefix="/api/issues", tags=["issues"])


@router.post("", response_model=IssueResponse, status_code=status.HTTP_201_CREATED)
async def create_issue_endpoint(
    issue_data: IssueCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await create_issue(db, issue_data, current_user.id)


@router.get("", response_model=IssueListResponse)
async def list_issues(
    project_id: int | None = None,
    sprint_id: int | None = None,
    board_id: int | None = None,
    assignee_id: int | None = None,
    status: str | None = None,
    issue_type: str | None = None,
    priority: str | None = None,
    page: int = 1,
    page_size: int = 50,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    issues, total = await get_issues(
        db, project_id, sprint_id, board_id, assignee_id,
        status, issue_type, priority, page, page_size,
    )
    return IssueListResponse(items=issues, total=total, page=page, page_size=page_size)


@router.get("/{issue_id}", response_model=IssueResponse)
async def get_issue(
    issue_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_issue_by_id(db, issue_id)


@router.put("/{issue_id}", response_model=IssueResponse)
async def update_issue_endpoint(
    issue_id: int,
    issue_data: IssueUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await update_issue(db, issue_id, issue_data, current_user.id)


@router.delete("/{issue_id}", status_code=204)
async def delete_issue_endpoint(
    issue_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    await delete_issue(db, issue_id)


@router.put("/{issue_id}/status", response_model=IssueResponse)
async def update_status(
    issue_id: int,
    status_data: IssueStatusUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await update_issue_status(db, issue_id, status_data, current_user.id)


@router.put("/{issue_id}/assign", response_model=IssueResponse)
async def assign(
    issue_id: int,
    assign_data: IssueAssignUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await assign_issue(db, issue_id, assign_data, current_user.id)


@router.put("/{issue_id}/move", response_model=IssueResponse)
async def move(
    issue_id: int,
    move_data: IssueMoveUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await move_issue(db, issue_id, move_data, current_user.id)


@router.post("/{issue_id}/link", response_model=IssueLinkResponse, status_code=status.HTTP_201_CREATED)
async def link_issue(
    issue_id: int,
    link_data: IssueLinkCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await create_issue_link(db, issue_id, link_data, current_user.id)


@router.get("/{issue_id}/links", response_model=list[IssueLinkResponse])
async def get_links(
    issue_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_issue_links(db, issue_id)


@router.get("/{issue_id}/subtasks", response_model=list[IssueResponse])
async def get_subtasks_endpoint(
    issue_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_subtasks(db, issue_id)


@router.get("/{issue_id}/activity", response_model=list[ActivityResponse])
async def get_activity(
    issue_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_issue_activity(db, issue_id)
