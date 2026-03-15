from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.user import User
from app.schemas.comment import CommentCreate, CommentUpdate, CommentResponse
from app.services.auth import get_current_user
from app.services.comment import create_comment, get_comments, get_comment_by_id, update_comment, delete_comment, get_replies

router = APIRouter(tags=["comments"])


@router.post("/api/issues/{issue_id}/comments", response_model=CommentResponse, status_code=status.HTTP_201_CREATED)
async def create_comment_endpoint(
    issue_id: int,
    comment_data: CommentCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await create_comment(db, issue_id, comment_data, current_user.id)


@router.get("/api/issues/{issue_id}/comments", response_model=list[CommentResponse])
async def list_comments(
    issue_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_comments(db, issue_id)


@router.put("/api/comments/{comment_id}", response_model=CommentResponse)
async def update_comment_endpoint(
    comment_id: int,
    comment_data: CommentUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await update_comment(db, comment_id, comment_data, current_user.id)


@router.delete("/api/comments/{comment_id}", status_code=204)
async def delete_comment_endpoint(
    comment_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    await delete_comment(db, comment_id, current_user.id)


@router.get("/api/comments/{comment_id}/replies", response_model=list[CommentResponse])
async def get_replies_endpoint(
    comment_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_replies(db, comment_id)
