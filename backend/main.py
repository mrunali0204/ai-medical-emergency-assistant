"""
AI Medical Emergency Assistant - Backend Server
Main entry point for the FastAPI application
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="AI Medical Emergency Assistant",
    description="AI-powered emergency medical guidance and triage system",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root endpoint
@app.get("/")
async def root():
    return {
        "message": "AI Medical Emergency Assistant API",
        "version": "1.0.0",
        "status": "running"
    }

# Health check endpoint
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "AI Medical Emergency Assistant"
    }

# Assessment endpoint (placeholder)
@app.post("/api/assess")
async def assess_emergency(data: dict):
    """
    Assess emergency situation and provide medical guidance
    """
    return {
        "assessment": "Processing emergency assessment...",
        "severity": "medium",
        "recommendations": ["Call emergency services", "Provide first aid if trained"]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
