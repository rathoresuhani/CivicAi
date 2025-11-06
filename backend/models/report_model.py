from sqlalchemy import Column, Integer, String, Float, DateTime
from database.db import Base
from datetime import datetime

class Report(Base):
    __tablename__ = "reports"

    id = Column(Integer, primary_key=True, index=True)
    image_path = Column(String, nullable=False)
    issue_type = Column(String, nullable=False)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    status = Column(String, default="Pending")  # Pending/Resolved
    created_at = Column(DateTime, default=datetime.utcnow)
