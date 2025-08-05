from pydantic import BaseModel

class BookingCreate(BaseModel):
    destination: str
    hotel: str
    guide: str
    food: str