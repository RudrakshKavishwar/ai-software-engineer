from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app import schemas, services
from app.db.session import get_db

router = APIRouter()

@router.post("/translate/", response_model=schemas.Translation)
def translate_text(translation: schemas.TranslationCreate, db: Session = Depends(get_db)):
    return services.translation.translate(db, translation)

@router.get("/translations/", response_model=List[schemas.Translation])
def get_translations(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    translations = services.translation.get_translations(db, skip=skip, limit=limit)
    return translations

@router.get("/translation/{translation_id}", response_model=schemas.Translation)
def get_translation(translation_id: int, db: Session = Depends(get_db)):
    translation = services.translation.get_translation(db, translation_id)
    if translation is None:
        raise HTTPException(status_code=404, detail="Translation not found")
    return translation

@router.delete("/translation/{translation_id}", response_model=schemas.Translation)
def delete_translation(translation_id: int, db: Session = Depends(get_db)):
    translation = services.translation.delete_translation(db, translation_id)
    if translation is None:
        raise HTTPException(status_code=404, detail="Translation not found")
    return translation