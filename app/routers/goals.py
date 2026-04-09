from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.sql import Goal, User
from app.models.domain import GoalCreate, GoalResponse
from typing import List

router = APIRouter(prefix="/goals", tags=["Goals"])

@router.post("/", response_model=GoalResponse)
def create_goal(user_id: int, goal: GoalCreate, db: Session = Depends(get_db)):
    new_goal = Goal(**goal.dict(), user_id=user_id)
    db.add(new_goal)
    db.commit()
    db.refresh(new_goal)
    return new_goal

@router.get("/{user_id}", response_model=List[GoalResponse])
def list_goals(user_id: int, db: Session = Depends(get_db)):
    return db.query(Goal).filter(Goal.user_id == user_id).all()
