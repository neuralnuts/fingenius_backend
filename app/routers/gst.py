from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.groq_parser import groq_parser
from app.models.sql import GSTInvoice
from app.models.domain import GSTInvoiceResponse
import io
import pdfplumber

router = APIRouter(prefix="/gst", tags=["GST"])

@router.post("/extract", response_model=GSTInvoiceResponse)
def extract_invoice(user_id: int, file: UploadFile = File(...), db: Session = Depends(get_db)):
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Invalid file type, please upload a PDF.")

    text = ""
    try:
        with pdfplumber.open(io.BytesIO(file.file.read())) as pdf:
            for page in pdf.pages:
                text += page.extract_text() + "\n"
    except Exception as e:
         raise HTTPException(status_code=400, detail=f"Error reading PDF: {str(e)}")

    details = groq_parser.extract_invoice_details(text)

    invoice = GSTInvoice(
        user_id=user_id,
        gstin=details.get("gstin", "UNKNOWN"),
        invoice_number=details.get("invoice_number", "UNKNOWN"),
        # invoice_date logic omitted for brevity
        total_amount=float(details.get("total_amount", 0)),
        tax_amount=float(details.get("tax_amount", 0)),
        vendor_name=details.get("vendor_name", "UNKNOWN"),
        raw_text=text[:1000]
    )
    db.add(invoice)
    db.commit()
    db.refresh(invoice)
    return invoice
