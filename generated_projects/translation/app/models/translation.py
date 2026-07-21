from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import declarative_base
from app.models import Base

class Translation(Base):
    __tablename__ = 'translations'

    id = Column(Integer, primary_key=True, index=True)
    english_text = Column(Text, nullable=False)
    hindi_text = Column(Text, nullable=False)
    created_at = Column(String, nullable=False)