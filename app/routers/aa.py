from fastapi import APIRouter, Depends, HTTPException
from app.services.aa_integration import aa_client
from pydantic import BaseModel

router = APIRouter(prefix="/aa", tags=["Account Aggregator"])

class ConsentRequest(BaseModel):
    mobile_number: str

class ConsentResponse(BaseModel):
    consent_handle: str
    status: str
    message: str

@router.post("/consent", response_model=ConsentResponse)
def create_consent(request: ConsentRequest):
    return aa_client.initiate_consent_request(request.mobile_number)

@router.get("/fetch/{consent_handle}")
def fetch_data(consent_handle: str):
    data = aa_client.fetch_fi_data(consent_handle)
    return {"message": "Data fetched successfully", "data": data}

@router.post("/callback")
def aa_webhook(payload: dict):
    # Handle async callbacks from AA
    print(f"Received AA Callback: {payload}")
    return {"status": "OK"}
