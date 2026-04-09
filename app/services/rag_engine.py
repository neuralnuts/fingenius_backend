import os
from langchain_community.vectorstores import Qdrant
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain.chains import RetrievalQA
from qdrant_client import QdrantClient
from qdrant_client.http import models

class FinancialRAG:
    def __init__(self):
        self.qdrant_url = os.getenv("QDRANT_URL", "http://localhost:6333")
        self.embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
        self.collection_name = "financial_knowledge"

        # Initialize Client
        self.client = QdrantClient(url=self.qdrant_url)

        # Create collection if not exists
        try:
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE),
            )
        except Exception:
            pass # Already exists

        self.vector_store = Qdrant(
            client=self.client,
            collection_name=self.collection_name,
            embeddings=self.embeddings,
        )

        self.llm = ChatGroq(temperature=0, model_name="llama-3.1-70b-versatile", groq_api_key=os.getenv("GROQ_API_KEY", "gsk_test"))
        self.qa_chain = RetrievalQA.from_chain_type(llm=self.llm, chain_type="stuff", retriever=self.vector_store.as_retriever())

    def ask_question(self, query: str) -> str:
        """
        Answers financial questions using RAG.
        """
        try:
            return self.qa_chain.run(query)
        except Exception as e:
            return f"Sorry, I couldn't process that. Error: {str(e)}"

    def add_documents(self, texts: list[str]):
        self.vector_store.add_texts(texts)

rag_engine = FinancialRAG()
