from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class AttachmentResponse(BaseModel):
    id: int
    filename: str
    file_path: str
    file_size: int
    content_type: str
    issue_id: int
    uploader_id: int
    created_at: datetime

    class Config:
        from_attributes = True
