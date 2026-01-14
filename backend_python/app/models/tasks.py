from app.database import Base
from sqlalchemy import Column, String, Integer, Date, DateTime
from sqlalchemy.sql import func

class Task(Base):
    __tablename__ = "task"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable = False)
    status = Column(String, nullable=False)
    due_date = Column(Date, nullable=False)
    created_at = Column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    started_at = Column(DateTime(timezone=True), nullable=True)
    done_at = Column(DateTime(timezone=True), nullable=True)