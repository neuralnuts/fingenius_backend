from typing import List, Optional
from datetime import datetime, date
from pydantic import BaseModel, Field, EmailStr

# --- User Models ---
class UserBase(BaseModel):
    phone_number: str = Field(..., pattern=r"^\+91[6-9]\d{9}$")
    full_name: str
    email: EmailStr
    pan_number: Optional[str] = Field(None, pattern=r"[A-Z]{5}[0-9]{4}[A-Z]{1}")

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    rupeeq_score: int
    created_at: datetime

    class Config:
        from_attributes = True

# --- Transaction Models ---
class TransactionBase(BaseModel):
    amount: float
    description: str
    transaction_date: datetime
    merchant_name: Optional[str] = None
    category: str = "Uncategorized"
    payment_mode: str = "UPI"  # UPI, CARD, NETBANKING

class TransactionCreate(TransactionBase):
    pass

class TransactionResponse(TransactionBase):
    id: int
    user_id: int
    is_recurring: bool = False

    class Config:
        from_attributes = True

# --- Goal Models ---
class GoalBase(BaseModel):
    title: str
    target_amount: float
    deadline: date
    icon: str = "🎯"

class GoalCreate(GoalBase):
    pass

class GoalResponse(GoalBase):
    id: int
    user_id: int
    current_amount: float = 0.0
    status: str = "ACTIVE" # ACTIVE, COMPLETED, MISSED

    class Config:
        from_attributes = True

# --- GST Invoice Models ---
class GSTInvoiceBase(BaseModel):
    gstin: str
    invoice_number: str
    invoice_date: date
    total_amount: float
    tax_amount: float
    vendor_name: str

class GSTInvoiceCreate(GSTInvoiceBase):
    raw_text: Optional[str] = None

class GSTInvoiceResponse(GSTInvoiceBase):
    id: int
    user_id: int
    status: str = "PROCESSED"

    class Config:
        from_attributes = True

# --- AI & Insights ---
class SpendingInsight(BaseModel):
    insight_text: str
    savings_potential: float
    actionable_step: str

class RupeeqScoreDetails(BaseModel):
    score: int
    factors: List[str]
    history: List[dict]
