from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from server.models import payment as payment_model
from server.schemas import payment as payment_schema
from server.database import get_db

router = APIRouter(prefix="/payments", tags=["Payments"])

@router.post("/pay")
def create_payment(payment: payment_schema.PaymentCreate, db: Session = Depends(get_db)):
    new_payment = payment_model.Payment(
        user_id=payment.user_id,
        card_number=payment.card_number,
        expiry_date=payment.expiry_date,
        cvv=payment.cvv
    )
    db.add(new_payment)
    db.commit()
    db.refresh(new_payment)
    return {"msg": "Payment successful", "payment_id": new_payment.id}
