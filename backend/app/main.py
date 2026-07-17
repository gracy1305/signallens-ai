from fastapi import FastAPI

from app.api.verification import router as verification_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Evidence Engine API",
    description="Explainable verification service for B2B buying signals.",
    version="0.1.0",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(verification_router)


@app.get("/")
def root():
    return {
        "project": "Evidence Engine",
        "status": "running",
        "version": "0.1.0",
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }