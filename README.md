# 🚀 AI API Gateway & Monitoring Pipeline

A production-ready AI text summarization API built with FastAPI and Google Gemini, containerized with Docker and deployed via GitHub Actions CI/CD pipeline.

## Features
- Text summarization with 3 styles: concise, detailed, bullet points
- Request logging and processing time tracking
- Health check endpoint for monitoring
- Fully containerized with Docker
- Automated testing and deployment via GitHub Actions CI/CD

## Tech Stack
- **Backend:** Python, FastAPI
- **AI/LLM:** Google Gemini 2.0 Flash
- **Containerization:** Docker, Docker Compose
- **CI/CD:** GitHub Actions
- **Testing:** Pytest

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /health | Health check |
| GET | / | Root endpoint |
| POST | /summarize | Summarize text |

## How to Run

### Without Docker
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### With Docker
```bash
docker-compose up --build
```

## Example Request
```json
POST /summarize
{
  "text": "Your long text here...",
  "style": "bullet"
}
```

## CI/CD Pipeline
Every push to main branch automatically:
1. Runs all tests
2. Builds Docker image
3. Deploys if tests pass