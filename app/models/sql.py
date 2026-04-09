from sqlalchemy import Boolean, Column, ForeignKey, Integer, String, Float, DateTime, Date, Text
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    phone_number = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    full_name = Column(String)
    hashed_password = Column(String)
    pan_number = Column(String, nullable=True)
    rupeeq_score = Column(Integer, default=300)
    created_at = Column(DateTime, default=datetime.utcnow)

    transactions = relationship("Transaction", back_populates="user")
    goals = relationship("Goal", back_populates="user")
    invoices = relationship("GSTInvoice", back_populates="user")

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    amount = Column(Float)
    description = Column(String)
    merchant_name = Column(String, nullable=True)
    category = Column(String, default="Uncategorized")
    transaction_date = Column(DateTime)
    payment_mode = Column(String, default="UPI")
    is_recurring = Column(Boolean, default=False)

    user = relationship("User", back_populates="transactions")

class Goal(Base):
    __tablename__ = "goals"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    title = Column(String)
    target_amount = Column(Float)
    current_amount = Column(Float, default=0.0)
    deadline = Column(Date)
    status = Column(String, default="ACTIVE")
    icon = Column(String, default="🎯")

    user = relationship("User", back_populates="goals")

class GSTInvoice(Base):
    __tablename__ = "gst_invoices"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    gstin = Column(String, index=True)
    invoice_number = Column(String)
    invoice_date = Column(Date)
    total_amount = Column(Float)
    tax_amount = Column(Float)
    vendor_name = Column(String)
    raw_text = Column(Text, nullable=True)
    status = Column(String, default="PROCESSED")

    user = relationship("User", back_populates="invoices")
