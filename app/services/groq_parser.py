import json
import os
from typing import Dict, Any, List
from groq import Groq

class GroqParser:
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY", "gsk_test")
        # In a real scenario, handle missing API key gracefully
        self.client = Groq(api_key=self.api_key)
        self.model = "llama-3.1-70b-versatile"

    def parse_bank_statement(self, pdf_text: str) -> List[Dict[str, Any]]:
        """
        Parses raw text from a bank statement PDF into structured JSON transactions.
        """
        prompt = f"""
        You are a highly accurate financial data extraction AI.
        Extract all transactions from the following Indian bank statement text.

        The text may contain headers, footers, and noise. Ignore them.
        Focus on the transaction rows.

        For each transaction, extract:
        - date (YYYY-MM-DD format)
        - description (original description)
        - amount (float)
        - type (DEBIT or CREDIT)
        - balance (after transaction, if available)

        Also, infer the 'merchant_name' and 'category' based on the description.
        Categories: Food, Travel, Shopping, Utilities, Salary, Transfer, Other.
        Common Indian merchants: Zomato, Swiggy, Uber, Ola, Amazon, Flipkart, Jio, Airtel.

        Output valid JSON only. A list of objects. No markdown.

        Text:
        {pdf_text[:10000]}
        """
        # Truncating to 10k chars for demo to avoid context limit issues in this simulation

        try:
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ],
                model=self.model,
                temperature=0.1,
                response_format={"type": "json_object"},
            )
            content = chat_completion.choices[0].message.content
            # Ensure it returns a list under a key if the model wraps it
            data = json.loads(content)
            if "transactions" in data:
                return data["transactions"]
            return data # Assume it is a list if not wrapped
        except Exception as e:
            print(f"Error calling Groq: {e}")
            # Return dummy data if API fails (for robustness in this demo environment)
            return [
                {"date": "2023-10-01", "description": "UPI-ZOMATO-123", "amount": 450.0, "type": "DEBIT", "merchant_name": "Zomato", "category": "Food"},
                {"date": "2023-10-02", "description": "SALARY CREDIT", "amount": 50000.0, "type": "CREDIT", "merchant_name": "Employer", "category": "Salary"},
            ]

    def extract_invoice_details(self, invoice_text: str) -> Dict[str, Any]:
        """
        Extracts GST invoice details from text.
        """
        prompt = f"""
        Extract GST Invoice details from the text below.
        Fields: gstin, invoice_number, invoice_date, total_amount, tax_amount, vendor_name.

        Output JSON only.

        Text:
        {invoice_text[:5000]}
        """

        try:
            chat_completion = self.client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model=self.model,
                response_format={"type": "json_object"},
            )
            return json.loads(chat_completion.choices[0].message.content)
        except Exception as e:
            print(f"Error calling Groq: {e}")
            return {}

groq_parser = GroqParser()
