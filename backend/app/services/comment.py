from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status

from app.models.comment import Comment
from app.models.activity import Activity, ActivityAction
from app.schemas.comment import CommentCreate, CommentUpdate


async def create_comment(db: AsyncSession, issue_id: int, comment_data: CommentCreate, author_id: int) -> Comment:
    comment = Comment(
        content=comment_data.content,
        issue_id=issue_id,
        author_id=author_id,
        parent_id=comment_data.parent_id,
    )
    db.add(comment)

    activity = Activity(
        issue_id=issue_id,
        user_id=author_id,
        action=ActivityAction.COMMENTED,
        new_value=comment_data.content[:200],
    )
    db.add(activity)
    await db.flush()
    return await get_comment_by_id(db, comment.id)


async def get_comments(db: AsyncSession, issue_id: int) -> list[Comment]:
    result = await db.execute(
        select(Comment)
        .where(Comment.issue_id == issue_id, Comment.parent_id.is_(None))
        .options(selectinload(Comment.author))
        .order_by(Comment.created_at.asc())
    )
    return list(result.scalars().all())


async def get_comment_by_id(db: AsyncSession, comment_id: int) -> Comment:
    result = await db.execute(
        select(Comment)
        .where(Comment.id == comment_id)
        .options(selectinload(Comment.author))
    )
    comment = result.scalar_one_or_none()
    if not comment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Comment not found")
    return comment


async def update_comment(db: AsyncSession, comment_id: int, comment_data: CommentUpdate, user_id: int) -> Comment:
    comment = await get_comment_by_id(db, comment_id)
    if comment.author_id != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to edit this comment")
    comment.content = comment_data.content
    await db.flush()
    return await get_comment_by_id(db, comment_id)


async def delete_comment(db: AsyncSession, comment_id: int, user_id: int) -> None:
    comment = await get_comment_by_id(db, comment_id)
    if comment.author_id != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to delete this comment")
    await db.delete(comment)
    await db.flush()


async def get_replies(db: AsyncSession, comment_id: int) -> list[Comment]:
    result = await db.execute(
        select(Comment)
        .where(Comment.parent_id == comment_id)
        .options(selectinload(Comment.author))
        .order_by(Comment.created_at.asc())
    )
    return list(result.scalars().all())
