from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from server.models import review as review_model
from server.schemas import review as review_schema
from server.database import get_db 

router = APIRouter(prefix="/reviews", tags=["Reviews"])

@router.post("/add-review")
def add_review(review: review_schema.ReviewCreate, db: Session = Depends(get_db)):
    new_review = review_model.Review(
        user_id=1,  # Ideally get from logged-in user session
        destination_id=review.destination_id,
        rating=review.rating,
        comment=review.comment
    )
    db.add(new_review)
    db.commit()
    db.refresh(new_review)
    return {"msg": "Review added successfully", "data": new_review.id}
