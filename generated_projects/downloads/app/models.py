from sqlalchemy import Column, Integer, String, DateTime, Boolean
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
from app.database import engine

Base = declarative_base()

class Download(Base):
    __tablename__ = 'downloads'
    id = Column(Integer, primary_key=True)
    filename = Column(String)
    filepath = Column(String)
    downloaded_at = Column(DateTime, default=datetime.utcnow)
    is_completed = Column(Boolean, default=False)

    def __repr__(self):
        return f'Download(id={self.id}, filename={self.filename}, filepath={self.filepath}, downloaded_at={self.downloaded_at}, is_completed={self.is_completed})'

Base.metadata.create_all(engine)