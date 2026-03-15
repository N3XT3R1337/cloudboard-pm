import os
import uuid

from fastapi import APIRouter, Depends, UploadFile, File, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import settings
from app.database import get_db
from app.models.user import User
from app.models.attachment import Attachment
from app.models.activity import Activity, ActivityAction
from app.schemas.attachment import AttachmentResponse
from app.services.auth import get_current_user

router = APIRouter(tags=["attachments"])


@router.post("/api/issues/{issue_id}/attachments", response_model=AttachmentResponse, status_code=status.HTTP_201_CREATED)
async def upload_attachment(
    issue_id: int,
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)

    ext = os.path.splitext(file.filename or "file")[1]
    stored_name = f"{uuid.uuid4().hex}{ext}"
    file_path = os.path.join(settings.UPLOAD_DIR, stored_name)

    content = await file.read()
    with open(file_path, "wb") as f:
        f.write(content)

    attachment = Attachment(
        filename=file.filename or "unnamed",
        file_path=file_path,
        file_size=len(content),
        content_type=file.content_type or "application/octet-stream",
        issue_id=issue_id,
        uploader_id=current_user.id,
    )
    db.add(attachment)

    activity = Activity(
        issue_id=issue_id,
        user_id=current_user.id,
        action=ActivityAction.ATTACHMENT_ADDED,
        new_value=file.filename,
    )
    db.add(activity)
    await db.flush()
    await db.refresh(attachment)
    return attachment


@router.get("/api/issues/{issue_id}/attachments", response_model=list[AttachmentResponse])
async def list_attachments(
    issue_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(select(Attachment).where(Attachment.issue_id == issue_id))
    return list(result.scalars().all())


@router.get("/api/attachments/{attachment_id}", response_model=AttachmentResponse)
async def get_attachment(
    attachment_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(select(Attachment).where(Attachment.id == attachment_id))
    attachment = result.scalar_one_or_none()
    if not attachment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Attachment not found")
    return attachment


@router.delete("/api/attachments/{attachment_id}", status_code=204)
async def delete_attachment(
    attachment_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(select(Attachment).where(Attachment.id == attachment_id))
    attachment = result.scalar_one_or_none()
    if not attachment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Attachment not found")
    if os.path.exists(attachment.file_path):
        os.remove(attachment.file_path)
    await db.delete(attachment)
    await db.flush()
