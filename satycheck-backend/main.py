from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.api import api_router

app = FastAPI(
    title="SatyCheck (SachAI) API",
    description="Backend API for the SachAI Truth Checker Platform",
    version="1.0.0"
)

# Allow CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For dev. Update in prod to specific origins.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
def read_root():
    return {"status": "ok", "message": "SachAI API is running"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
