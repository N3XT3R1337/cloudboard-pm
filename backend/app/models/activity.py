import enum
from datetime import datetime

from sqlalchemy import String, Integer, ForeignKey, Enum, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class ActivityAction(str, enum.Enum):
    CREATED = "created"
    UPDATED = "updated"
    COMMENTED = "commented"
    STATUS_CHANGED = "status_changed"
    ASSIGNED = "assigned"
    PRIORITY_CHANGED = "priority_changed"
    SPRINT_CHANGED = "sprint_changed"
    EPIC_CHANGED = "epic_changed"
    LABELED = "labeled"
    LINKED = "linked"
    ATTACHMENT_ADDED = "attachment_added"
    TIME_LOGGED = "time_logged"


class Activity(Base):
    __tablename__ = "activities"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    issue_id: Mapped[int] = mapped_column(Integer, ForeignKey("issues.id", ondelete="CASCADE"), nullable=False)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False)
    action: Mapped[ActivityAction] = mapped_column(Enum(ActivityAction), nullable=False)
    field_changed: Mapped[str | None] = mapped_column(String(100), nullable=True)
    old_value: Mapped[str | None] = mapped_column(String(500), nullable=True)
    new_value: Mapped[str | None] = mapped_column(String(500), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), nullable=False)

    issue = relationship("Issue", back_populates="activities")
    user = relationship("User", back_populates="activities")
