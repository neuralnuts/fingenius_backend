import uuid
from typing import Dict, Any

class SahamatiAA:
    """
    Mock implementation of Sahamati Account Aggregator integration.
    In a real system, this would interact with the AA Sandbox APIs.
    """

    def initiate_consent_request(self, mobile_number: str) -> Dict[str, Any]:
        """
        Creates a consent handle.
        """
        consent_handle = str(uuid.uuid4())
        # Simulate API call to AA
        return {
            "consent_handle": consent_handle,
            "status": "PENDING",
            "message": f"Consent request sent to {mobile_number}. Please approve in your AA app."
        }

    def fetch_fi_data(self, consent_handle: str) -> Dict[str, Any]:
        """
        Fetches Financial Information (FI) once consent is active.
        """
        # Simulate fetching data
        return {
            "consent_handle": consent_handle,
            "data": [
                {
                    "type": "deposit",
                    "summary": {
                        "currentBalance": "50000.00",
                        "currency": "INR"
                    },
                    "transactions": [
                        # Mock transactions that would be parsed similar to PDF
                        {"txnId": "1", "amount": "100", "type": "DEBIT", "narration": "UPI/Zomato"}
                    ]
                }
            ]
        }

aa_client = SahamatiAA()
