from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.groq_parser import groq_parser
from app.models.sql import Transaction, User
from typing import List
import pdfplumber
import io

router = APIRouter(prefix="/upload", tags=["Upload"])

@router.post("/statement")
def upload_bank_statement(user_id: int, file: UploadFile = File(...), db: Session = Depends(get_db)):
    """
    Uploads a bank statement PDF, extracts transactions using Groq Llama-3, and saves them.
    """
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Invalid file type")

    # Read PDF
    text = ""
    with pdfplumber.open(io.BytesIO(file.file.read())) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"

    # AI Parsing
    transactions_data = groq_parser.parse_bank_statement(text)

    # Save to DB
    saved_count = 0
    for tx in transactions_data:
        # Basic validation/conversion would be needed here
        try:
            new_tx = Transaction(
                user_id=user_id,
                amount=float(tx.get("amount", 0)),
                description=tx.get("description", ""),
                transaction_date=tx.get("date"), # Needs datetime parsing
                category=tx.get("category", "Uncategorized"),
                merchant_name=tx.get("merchant_name", None),
                payment_mode="UPI" # Simplified
            )
            db.add(new_tx)
            saved_count += 1
        except Exception as e:
            print(f"Skipping tx: {e}")
            continue

    db.commit()

    return {"message": f"Successfully parsed and saved {saved_count} transactions."}
