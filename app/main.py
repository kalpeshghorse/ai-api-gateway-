import os
import time
import logging
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
from app.summarizer import summarize_text

load_dotenv()

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="AI API Gateway",
    description="Production-ready AI text summarization API with monitoring",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request model
class SummarizeRequest(BaseModel):
    text: str
    style: str = "concise"  # concise, detailed, bullet

# Response model
class SummarizeResponse(BaseModel):
    summary: str
    style: str
    processing_time_ms: float
    char_count: int

@app.get("/health")
def health_check():
    logger.info("Health check called")
    return {
        "status": "healthy",
        "model": "gemini-2.0-flash",
        "version": "1.0.0"
    }

@app.get("/")
def root():
    return {"message": "AI API Gateway is running. Visit /docs for API documentation."}

@app.post("/summarize", response_model=SummarizeResponse)
def summarize(request: SummarizeRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")

    if len(request.text) > 10000:
        raise HTTPException(status_code=400, detail="Text too long. Max 10000 characters.")

    valid_styles = ["concise", "detailed", "bullet"]
    if request.style not in valid_styles:
        raise HTTPException(status_code=400, detail=f"Style must be one of {valid_styles}")

    logger.info(f"Summarization request: style={request.style}, chars={len(request.text)}")

    start = time.time()
    try:
        summary = summarize_text(request.text, request.style)
    except Exception as e:
        logger.error(f"Summarization failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Summarization failed. Please try again.")
    
    processing_time = (time.time() - start) * 1000
    logger.info(f"Summarization complete in {processing_time:.2f}ms")

    return SummarizeResponse(
        summary=summary,
        style=request.style,
        processing_time_ms=round(processing_time, 2),
        char_count=len(request.text)
    )