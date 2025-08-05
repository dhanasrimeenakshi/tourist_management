
from sqlalchemy import Column, Integer, String, DateTime
from server.database import Base
from datetime import datetime

class Booking(Base):
    __tablename__ = "bookings"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    destination = Column(String(100))
    hotel = Column(String(100))
    guide = Column(String(100))
    food = Column(String(100))
    created_at = Column(DateTime, default=datetime.utcnow)

