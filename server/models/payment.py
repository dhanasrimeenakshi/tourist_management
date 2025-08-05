from sqlalchemy import Column, Integer, String, ForeignKey, TIMESTAMP, DateTime
from server.database import Base
from datetime import datetime

class Payment(Base):
    __tablename__ = "payments"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    card_number = Column(String(20), nullable=False)
    expiry_date = Column(String(10), nullable=False)
    cvv = Column(String(5), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
