from pydantic import BaseModel

class TranslationBase(BaseModel):
    english_text: str
    hindi_text: str

class TranslationCreate(TranslationBase):
    pass

class TranslationUpdate(BaseModel):
    english_text: str = None
    hindi_text: str = None

class Translation(TranslationBase):
    id: int

    class Config:
        orm_mode = True