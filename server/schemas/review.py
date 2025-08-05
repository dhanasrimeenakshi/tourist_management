
from pydantic import BaseModel

class ReviewCreate(BaseModel):
    destination_id: int
    rating: int
    comment: str