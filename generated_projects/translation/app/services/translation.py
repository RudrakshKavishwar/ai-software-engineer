from fastapi import HTTPException
from app.models.translation import Translation
from app.schemas.translation import TranslationCreate, TranslationResponse
from sqlalchemy.orm import Session

class TranslationService:
    @staticmethod
    def create_translation(db: Session, translation: TranslationCreate) -> TranslationResponse:
        db_translation = Translation(**translation.dict())
        db.add(db_translation)
        db.commit()
        db.refresh(db_translation)
        return TranslationResponse.from_orm(db_translation)

    @staticmethod
    def get_translation(db: Session, translation_id: int) -> TranslationResponse:
        db_translation = db.query(Translation).filter(Translation.id == translation_id).first()
        if not db_translation:
            raise HTTPException(status_code=404, detail="Translation not found")
        return TranslationResponse.from_orm(db_translation)

    @staticmethod
    def get_all_translations(db: Session, skip: int = 0, limit: int = 100) -> list[TranslationResponse]:
        translations = db.query(Translation).offset(skip).limit(limit).all()
        return [TranslationResponse.from_orm(translation) for translation in translations]

    @staticmethod
    def update_translation(db: Session, translation_id: int, translation: TranslationCreate) -> TranslationResponse:
        db_translation = db.query(Translation).filter(Translation.id == translation_id).first()
        if not db_translation:
            raise HTTPException(status_code=404, detail="Translation not found")
        for key, value in translation.dict().items():
            setattr(db_translation, key, value)
        db.commit()
        db.refresh(db_translation)
        return TranslationResponse.from_orm(db_translation)

    @staticmethod
    def delete_translation(db: Session, translation_id: int) -> TranslationResponse:
        db_translation = db.query(Translation).filter(Translation.id == translation_id).first()
        if not db_translation:
            raise HTTPException(status_code=404, detail="Translation not found")
        db.delete(db_translation)
        db.commit()
        return TranslationResponse.from_orm(db_translation)