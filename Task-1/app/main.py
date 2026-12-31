from fastapi import FastAPI
from app.database import Base, engine
from app.auth import router as auth_router
from app.documents import router as document_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Multi-Tenant RAG API")

app.include_router(auth_router)
app.include_router(document_router)


@app.get("/")
def home():
    return {"message": "RAG API running"}


@app.get("/health")
def health():
    return {"status": "ok"}