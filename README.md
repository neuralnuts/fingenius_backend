# Rupeeq - CRED for Gen-Z

A complete backend architecture for a Gen-Z fintech app featuring AI-powered insights, financial scoring, and automated nudges.

## Features

- **Rupeeq Score**: Real-time financial health score (0-900).
- **AI Insights**: "Skip 3 Zomato orders -> Save ₹8,400".
- **PDF Parsing**: 100% accurate bank statement extraction using Groq Llama-3.
- **RAG QA**: Financial assistant using Qdrant vector DB.
- **GST Extraction**: Automated invoice parsing.
- **Architecture**: FastAPI, PostgreSQL, Redis, Feast, Celery, Docker.

## Tech Stack

- **Backend**: Python 3.11, FastAPI
- **Database**: PostgreSQL
- **Cache/Queue**: Redis
- **Vector DB**: Qdrant
- **Feature Store**: Feast
- **AI**: Groq (Llama-3.1-70B), LangChain
- **Workers**: Celery

## Quick Start

### Prerequisites
- Docker & Docker Compose
- Groq API Key (Optional, defaults to mock/test key)

### Run Everything
```bash
# 1. Generate dummy data for Feature Store
python scripts/generate_data.py

# 2. Build and Start Services
docker-compose up --build
```

Access the services:
- **API Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **Dashboard**: [http://localhost:8501](http://localhost:8501)

### Environment Variables
Create a `.env` file (optional, defaults provided in config):
```
POSTGRES_URL=postgresql://user:password@db:5432/rupeeq
REDIS_URL=redis://redis:6379/0
QDRANT_URL=http://qdrant:6333
GROQ_API_KEY=your_groq_key
```

## Folder Structure
```
├── app/                  # Main application code
│   ├── models/           # Pydantic & SQLAlchemy models
│   ├── routers/          # API Endpoints
│   ├── services/         # Business logic (Scoring, AI, Parser)
├── feature_repo/         # Feast Feature Store definitions
├── dashboard/            # Streamlit Admin/User Dashboard
├── scripts/              # Utilities (Data Gen)
└── docker-compose.yml    # Infrastructure orchestration
```
