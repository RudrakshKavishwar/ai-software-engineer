from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class DownloadBase(BaseModel):
    url: str
    filename: str

class DownloadCreate(DownloadBase):
    pass

class Download(DownloadBase):
    id: int
    created_at: datetime
    status: str

    class Config:
        orm_mode = True

class DownloadUpdate(BaseModel):
    url: Optional[str] = None
    filename: Optional[str] = None
    status: Optional[str] = None

    class Config:
        orm_mode = True