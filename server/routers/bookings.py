from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from server.models import booking as booking_model     
from server.schemas import booking as booking_schema   
from server.database import get_db                     

router = APIRouter(prefix="/bookings", tags=["Bookings"])

@router.post("/book")
def create_booking(booking: booking_schema.BookingCreate, db: Session = Depends(get_db)):
    new_booking = booking_model.Booking(
        user_id=1,  
        destination=booking.destination,
        hotel=booking.hotel,
        guide=booking.guide,
        food=booking.food
    )
    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)
    return {"msg": "Booking successful", "booking_id": new_booking.id}