from fastapi import APIRouter
from app.services.rag_engine import rag_engine
from pydantic import BaseModel

class QuestionRequest(BaseModel):
    query: str

class AnswerResponse(BaseModel):
    answer: str

router = APIRouter(prefix="/rag", tags=["RAG Support"])

@router.post("/ask", response_model=AnswerResponse)
def ask_financial_question(request: QuestionRequest):
    answer = rag_engine.ask_question(request.query)
    return {"answer": answer}

@router.post("/ingest")
def ingest_knowledge():
    # Helper to add basic financial knowledge
    docs = [
        "A mutual fund is an investment vehicle that pools money from many investors to purchase securities.",
        "The Rupeeq Score helps young adults with thin credit files get access to credit.",
        "Saving 20% of your income is recommended for financial health.",
        "GST is the Goods and Services Tax in India."
    ]
    rag_engine.add_documents(docs)
    return {"message": "Knowledge base updated"}
