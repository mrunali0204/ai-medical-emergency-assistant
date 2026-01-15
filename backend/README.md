# AI Medical Emergency Assistant - Backend

Backend API for the AI Medical Emergency Assistant application.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Create `.env` file from `.env.example`:
```bash
cp .env.example .env
```

3. Set your OpenAI API key in the `.env` file

4. Run the server:
```bash
python main.py
```

The server will start on `http://localhost:8000`

## API Endpoints

- `GET /` - Root endpoint
- `GET /health` - Health check
- `POST /api/assess` - Emergency assessment endpoint

## Project Structure

- `main.py` - FastAPI application entry point
- `ai_service.py` - AI integration and medical assessment logic
- `requirements.txt` - Python dependencies
