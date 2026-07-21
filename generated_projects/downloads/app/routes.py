from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Download
from app.schemas import DownloadCreate, DownloadResponse
from app.services import download_service

router = APIRouter()

@router.post("/downloads/", response_model=DownloadResponse)
def create_download(download: DownloadCreate, db: Session = Depends(get_db)):
    db_download = download_service.create_download(db, download)
    return db_download

@router.get("/downloads/", response_model=list[DownloadResponse])
def read_downloads(db: Session = Depends(get_db)):
    db_downloads = download_service.get_downloads(db)
    return db_downloads

@router.get("/downloads/{download_id}", response_model=DownloadResponse)
def read_download(download_id: int, db: Session = Depends(get_db)):
    db_download = download_service.get_download(db, download_id)
    if db_download is None:
        raise HTTPException(status_code=404, detail="Download not found")
    return db_download

@router.put("/downloads/{download_id}", response_model=DownloadResponse)
def update_download(download_id: int, download: DownloadCreate, db: Session = Depends(get_db)):
    db_download = download_service.get_download(db, download_id)
    if db_download is None:
        raise HTTPException(status_code=404, detail="Download not found")
    db_download = download_service.update_download(db, db_download, download)
    return db_download

@router.delete("/downloads/{download_id}")
def delete_download(download_id: int, db: Session = Depends(get_db)):
    db_download = download_service.get_download(db, download_id)
    if db_download is None:
        raise HTTPException(status_code=404, detail="Download not found")
    download_service.delete_download(db, db_download)
    return JSONResponse(status_code=200, content={"message": "Download deleted successfully"})