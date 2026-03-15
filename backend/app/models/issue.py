import enum
from datetime import datetime, date

from sqlalchemy import String, Integer, Float, ForeignKey, Enum, DateTime, Date, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class IssueType(str, enum.Enum):
    STORY = "story"
    BUG = "bug"
    TASK = "task"
    SUBTASK = "subtask"
    EPIC = "epic"


class IssueStatus(str, enum.Enum):
    BACKLOG = "backlog"
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    IN_REVIEW = "in_review"
    DONE = "done"
    CANCELLED = "cancelled"


class IssuePriority(str, enum.Enum):
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class Issue(Base):
    __tablename__ = "issues"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    key: Mapped[str] = mapped_column(String(50), unique=True, nullable=False, index=True)
    title: Mapped[str] = mapped_column(String(500), nullable=False)
    description: Mapped[str | None] = mapped_column(String(10000), nullable=True)
    issue_type: Mapped[IssueType] = mapped_column(Enum(IssueType), default=IssueType.TASK, nullable=False)
    status: Mapped[IssueStatus] = mapped_column(Enum(IssueStatus), default=IssueStatus.BACKLOG, nullable=False)
    priority: Mapped[IssuePriority] = mapped_column(Enum(IssuePriority), default=IssuePriority.MEDIUM, nullable=False)
    story_points: Mapped[int | None] = mapped_column(Integer, nullable=True)
    original_estimate: Mapped[float | None] = mapped_column(Float, nullable=True)
    time_spent: Mapped[float | None] = mapped_column(Float, default=0, nullable=True)
    project_id: Mapped[int] = mapped_column(Integer, ForeignKey("projects.id"), nullable=False)
    board_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("boards.id"), nullable=True)
    sprint_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("sprints.id"), nullable=True)
    epic_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("epics.id"), nullable=True)
    parent_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("issues.id"), nullable=True)
    assignee_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("users.id"), nullable=True)
    reporter_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False)
    position: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    due_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    project = relationship("Project", back_populates="issues")
    board = relationship("Board", back_populates="issues")
    sprint = relationship("Sprint", back_populates="issues")
    epic = relationship("Epic", back_populates="issues")
    parent = relationship("Issue", remote_side="Issue.id", back_populates="subtasks")
    subtasks = relationship("Issue", back_populates="parent")
    assignee = relationship("User", back_populates="assigned_issues", foreign_keys=[assignee_id])
    reporter = relationship("User", back_populates="reported_issues", foreign_keys=[reporter_id])
    comments = relationship("Comment", back_populates="issue", cascade="all, delete-orphan")
    attachments = relationship("Attachment", back_populates="issue", cascade="all, delete-orphan")
    time_entries = relationship("TimeEntry", back_populates="issue", cascade="all, delete-orphan")
    labels = relationship("Label", secondary="issue_labels", back_populates="issues")
    activities = relationship("Activity", back_populates="issue", cascade="all, delete-orphan")
    source_links = relationship("IssueLink", foreign_keys="IssueLink.source_issue_id", back_populates="source_issue", cascade="all, delete-orphan")
    target_links = relationship("IssueLink", foreign_keys="IssueLink.target_issue_id", back_populates="target_issue", cascade="all, delete-orphan")
