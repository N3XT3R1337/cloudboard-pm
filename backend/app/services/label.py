from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status

from app.models.label import Label, IssueLabel
from app.models.activity import Activity, ActivityAction
from app.schemas.label import LabelCreate, LabelUpdate


async def create_label(db: AsyncSession, label_data: LabelCreate) -> Label:
    label = Label(
        name=label_data.name,
        color=label_data.color,
        project_id=label_data.project_id,
    )
    db.add(label)
    await db.flush()
    await db.refresh(label)
    return label


async def get_labels(db: AsyncSession, project_id: int) -> list[Label]:
    result = await db.execute(
        select(Label).where(Label.project_id == project_id).order_by(Label.name)
    )
    return list(result.scalars().all())


async def get_label_by_id(db: AsyncSession, label_id: int) -> Label:
    result = await db.execute(select(Label).where(Label.id == label_id))
    label = result.scalar_one_or_none()
    if not label:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Label not found")
    return label


async def update_label(db: AsyncSession, label_id: int, label_data: LabelUpdate) -> Label:
    label = await get_label_by_id(db, label_id)
    update_dict = label_data.model_dump(exclude_unset=True)
    for key, value in update_dict.items():
        setattr(label, key, value)
    await db.flush()
    await db.refresh(label)
    return label


async def delete_label(db: AsyncSession, label_id: int) -> None:
    label = await get_label_by_id(db, label_id)
    await db.delete(label)
    await db.flush()


async def set_issue_labels(db: AsyncSession, issue_id: int, label_ids: list[int], user_id: int) -> list[Label]:
    await db.execute(delete(IssueLabel).where(IssueLabel.issue_id == issue_id))

    for label_id in label_ids:
        db.add(IssueLabel(issue_id=issue_id, label_id=label_id))

    activity = Activity(
        issue_id=issue_id,
        user_id=user_id,
        action=ActivityAction.LABELED,
        field_changed="labels",
        new_value=str(label_ids),
    )
    db.add(activity)
    await db.flush()

    result = await db.execute(select(Label).where(Label.id.in_(label_ids)))
    return list(result.scalars().all())
