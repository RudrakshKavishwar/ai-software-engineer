from datetime import date
from sqlalchemy import Column, Integer, Date
from app.database import Base

class DailySteps(Base):
    __tablename__ = "daily_steps"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(Date, unique=True, index=True)
    steps = Column(Integer)

    def __repr__(self):
        return f"<DailySteps date={self.date} steps={self.steps}>"