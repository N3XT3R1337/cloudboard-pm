from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.user import User
from app.models.issue import Issue
from app.schemas.issue import IssueResponse, IssueListResponse
from app.services.auth import get_current_user
from app.services.query_parser import parse_query

router = APIRouter(prefix="/api/search", tags=["search"])


class SearchRequest(BaseModel):
    query: str
    page: int = 1
    page_size: int = 50


class Suggestion(BaseModel):
    type: str
    value: str
    label: str


@router.post("/issues", response_model=IssueListResponse)
async def search_issues(
    search: SearchRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        filters, order_by = parse_query(search.query)
    except (ValueError, IndexError) as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid query: {str(e)}",
        )

    query = select(Issue).options(
        selectinload(Issue.assignee),
        selectinload(Issue.reporter),
    )

    for f in filters:
        query = query.where(f)

    if order_by:
        for o in order_by:
            query = query.order_by(o)
    else:
        query = query.order_by(Issue.created_at.desc())

    from sqlalchemy import func
    count_query = select(func.count()).select_from(query.subquery())
    total_result = await db.execute(count_query)
    total = total_result.scalar() or 0

    query = query.offset((search.page - 1) * search.page_size).limit(search.page_size)
    result = await db.execute(query)
    issues = list(result.scalars().unique().all())

    return IssueListResponse(items=issues, total=total, page=search.page, page_size=search.page_size)


@router.get("/suggestions", response_model=list[Suggestion])
async def get_suggestions(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    suggestions = [
        Suggestion(type="field", value="status", label="Status"),
        Suggestion(type="field", value="priority", label="Priority"),
        Suggestion(type="field", value="assignee", label="Assignee"),
        Suggestion(type="field", value="reporter", label="Reporter"),
        Suggestion(type="field", value="type", label="Issue Type"),
        Suggestion(type="field", value="sprint", label="Sprint"),
        Suggestion(type="field", value="epic", label="Epic"),
        Suggestion(type="field", value="story_points", label="Story Points"),
        Suggestion(type="field", value="created_at", label="Created At"),
        Suggestion(type="field", value="due_date", label="Due Date"),
        Suggestion(type="operator", value="=", label="Equals"),
        Suggestion(type="operator", value="!=", label="Not Equals"),
        Suggestion(type="operator", value="IN", label="In List"),
        Suggestion(type="operator", value="~", label="Contains"),
        Suggestion(type="keyword", value="AND", label="AND"),
        Suggestion(type="keyword", value="OR", label="OR"),
        Suggestion(type="keyword", value="ORDER BY", label="Order By"),
        Suggestion(type="status", value="backlog", label="Backlog"),
        Suggestion(type="status", value="todo", label="To Do"),
        Suggestion(type="status", value="in_progress", label="In Progress"),
        Suggestion(type="status", value="in_review", label="In Review"),
        Suggestion(type="status", value="done", label="Done"),
        Suggestion(type="status", value="cancelled", label="Cancelled"),
        Suggestion(type="priority", value="critical", label="Critical"),
        Suggestion(type="priority", value="high", label="High"),
        Suggestion(type="priority", value="medium", label="Medium"),
        Suggestion(type="priority", value="low", label="Low"),
    ]
    return suggestions
