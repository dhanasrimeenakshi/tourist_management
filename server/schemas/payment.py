from pydantic import BaseModel

class PaymentCreate(BaseModel):
    user_id: int
    card_number: str
    expiry_date: str
    cvv: str
