from fastapi import FastAPI
from app.database import init_db
from app.routers import auth, upload, score, insights, goals, gst, rag, aa
from app.config import settings

app = FastAPI(title="Rupeeq Backend", version="1.0.0")

@app.on_event("startup")
def on_startup():
    init_db()

app.include_router(auth.router)
app.include_router(upload.router)
app.include_router(score.router)
app.include_router(insights.router)
app.include_router(goals.router)
app.include_router(gst.router)
app.include_router(rag.router)
app.include_router(aa.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to Rupeeq API - The CRED for Gen-Z"}
