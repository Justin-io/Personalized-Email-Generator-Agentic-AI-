from fastapi import FastAPI
from app.api.v1 import generator
from app.core.config import settings
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Deep MVP: Personalized Marketing Email Generator",
    description="Hyper-personalized sales email generator using Google Gemini & Grounding.",
    version="0.2.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allow all for MVP dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(generator.router, prefix="/api/v1", tags=["generation"])
# app.include_router(trainer.router, prefix="/api/v1", tags=["training"])

@app.get("/")
async def root():
    return {"message": "Welcome to the Deep MVP Email Generator API"}
