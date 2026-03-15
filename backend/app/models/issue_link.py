import enum
from datetime import datetime

from sqlalchemy import Integer, ForeignKey, Enum, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class LinkType(str, enum.Enum):
    BLOCKS = "blocks"
    IS_BLOCKED_BY = "is_blocked_by"
    RELATES_TO = "relates_to"
    DUPLICATES = "duplicates"
    IS_DUPLICATED_BY = "is_duplicated_by"


class IssueLink(Base):
    __tablename__ = "issue_links"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    source_issue_id: Mapped[int] = mapped_column(Integer, ForeignKey("issues.id", ondelete="CASCADE"), nullable=False)
    target_issue_id: Mapped[int] = mapped_column(Integer, ForeignKey("issues.id", ondelete="CASCADE"), nullable=False)
    link_type: Mapped[LinkType] = mapped_column(Enum(LinkType), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), nullable=False)

    source_issue = relationship("Issue", foreign_keys=[source_issue_id], back_populates="source_links")
    target_issue = relationship("Issue", foreign_keys=[target_issue_id], back_populates="target_links")
