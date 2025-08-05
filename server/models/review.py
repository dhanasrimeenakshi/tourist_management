
from sqlalchemy import Column, Integer, String, DateTime
from server.database import Base
from datetime import datetime
class Review(Base):
    __tablename__ = "reviews"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    destination_id = Column(Integer)
    rating = Column(Integer)
    comment = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)