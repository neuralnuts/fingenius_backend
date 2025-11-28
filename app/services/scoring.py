from typing import List, Dict
from sqlalchemy.orm import Session
from app.models.sql import User, Transaction

class ScoringEngine:
    def calculate_rupeeq_score(self, user: User, db: Session) -> int:
        """
        Calculates the Rupeeq Score (0-900) based on financial health.

        Formula weights (Simplified):
        - Savings Rate (30%)
        - Consistency of Income (20%)
        - Spending vs Income Ratio (20%)
        - Lack of Overdraft/Bounces (15%)
        - Bill Payments (15%)
        """

        transactions = user.transactions
        if not transactions:
            return 300 # Base score for thin file

        income = sum(t.amount for t in transactions if t.amount > 0 and t.category == "Salary") # Simplified logic
        expenses = sum(t.amount for t in transactions if t.amount > 0 and t.payment_mode != "CREDIT") # Assuming DEBIT logic

        # 1. Savings Rate
        savings_rate = (income - expenses) / income if income > 0 else 0
        savings_score = min(savings_rate * 100 * 3, 300) # Max 300 points

        # 2. Spending Velocity (Mocked logic)
        velocity_score = 150

        # 3. Penalties (Bounces)
        penalties = 0

        total_score = 300 + savings_score + velocity_score - penalties

        # Cap at 900
        final_score = min(max(int(total_score), 300), 900)

        # Update user record
        user.rupeeq_score = final_score
        db.commit()

        return final_score

scoring_engine = ScoringEngine()
