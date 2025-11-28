from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.scoring import scoring_engine
from app.models.sql import User
from app.models.domain import RupeeqScoreDetails

router = APIRouter(prefix="/score", tags=["Rupeeq Score"])

@router.get("/{user_id}", response_model=RupeeqScoreDetails)
def get_score(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return {"score": 0, "factors": [], "history": []}

    # Recalculate or fetch cached score
    # In production, this would read from Feast/Redis
    current_score = scoring_engine.calculate_rupeeq_score(user, db)

    return {
        "score": current_score,
        "factors": ["Good Savings Rate", "Consistent UPI Usage"],
        "history": [{"date": "2023-10-01", "score": 720}]
    }
