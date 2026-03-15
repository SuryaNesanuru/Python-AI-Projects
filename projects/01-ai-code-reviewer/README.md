# AI Code Reviewer

Automated AI-powered code reviewer for Python and JavaScript.

## Features
- Upload Python or JS file
- AI reviews code
- Suggest improvements
- Show complexity warnings
- Display formatted report

## Setup
1. Create a `.env` file from `.env.example` and add your `OPENAI_API_KEY`.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the server: `uvicorn main:app --reload`

## API Endpoints
- `POST /review/`: Upload a file for review.
- `GET /health/`: Health check.
