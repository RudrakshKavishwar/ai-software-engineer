from pydantic import BaseModel
from typing import Optional

class TranslationBase(BaseModel):
    english_text: str
    hindi_text: Optional[str] = None

class TranslationCreate(TranslationBase):
    pass

class Translation(TranslationBase):
    id: int

    class Config:
        orm_mode = True