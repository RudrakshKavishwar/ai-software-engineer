from app.database import SessionLocal
from app.models import Download
from app.schemas import DownloadCreate, DownloadUpdate
from typing import List
from sqlalchemy.orm import Session
from fastapi import HTTPException
from fastapi import status

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def create_download(db: Session, download: DownloadCreate):
    db_download = Download(**download.dict())
    db.add(db_download)
    db.commit()
    db.refresh(db_download)
    return db_download

def get_download(db: Session, download_id: int):
    return db.query(Download).filter(Download.id == download_id).first()

def get_downloads(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Download).offset(skip).limit(limit).all()

def update_download(db: Session, download_id: int, download: DownloadUpdate):
    db_download = get_download(db, download_id)
    if not db_download:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Download not found"
        )
    update_data = download.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_download, key, value)
    db.commit()
    db.refresh(db_download)
    return db_download

def delete_download(db: Session, download_id: int):
    db_download = get_download(db, download_id)
    if not db_download:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Download not found"
        )
    db.delete(db_download)
    db.commit()
    return {"message": "Download deleted successfully"}