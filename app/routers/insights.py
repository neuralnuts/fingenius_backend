from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.domain import SpendingInsight

router = APIRouter(prefix="/insights", tags=["Insights"])

@router.get("/{user_id}", response_model=list[SpendingInsight])
def get_insights(user_id: int, db: Session = Depends(get_db)):
    # Mock AI insights logic based on transactions
    # Ideally calls an LLM with aggregated transaction data

    return [
        {
            "insight_text": "You spent ₹4,500 on Zomato/Swiggy last month.",
            "savings_potential": 2000.0,
            "actionable_step": "Limit ordering to weekends only to save ₹24,000/year."
        },
        {
            "insight_text": "Your subscription to Netflix & Hotstar overlaps.",
            "savings_potential": 899.0,
            "actionable_step": "Cancel one service you use less frequently."
        }
    ]
