from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.user import User
from app.schemas.label import LabelCreate, LabelUpdate, LabelResponse, IssueLabelUpdate
from app.services.auth import get_current_user
from app.services.label import create_label, get_labels, update_label, delete_label, set_issue_labels

router = APIRouter(tags=["labels"])


@router.post("/api/labels", response_model=LabelResponse, status_code=status.HTTP_201_CREATED)
async def create_label_endpoint(
    label_data: LabelCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await create_label(db, label_data)


@router.get("/api/labels", response_model=list[LabelResponse])
async def list_labels(
    project_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_labels(db, project_id)


@router.put("/api/labels/{label_id}", response_model=LabelResponse)
async def update_label_endpoint(
    label_id: int,
    label_data: LabelUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await update_label(db, label_id, label_data)


@router.delete("/api/labels/{label_id}", status_code=204)
async def delete_label_endpoint(
    label_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    await delete_label(db, label_id)


@router.post("/api/issues/{issue_id}/labels", response_model=list[LabelResponse])
async def set_labels(
    issue_id: int,
    label_data: IssueLabelUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await set_issue_labels(db, issue_id, label_data.label_ids, current_user.id)
