# AI Meeting Notes Summarizer

A tool to transcribe meeting audio and generate intelligent summaries, action items, and key decisions.

## Features
- Upload meeting transcript or audio (MP3, WAV, etc.)
- Convert speech to text using OpenAI Whisper
- AI generates:
  - Meeting summary
  - Action items (with owners if applicable)
  - Key decisions made

## Setup
1. Create a `.env` file from `.env.example` and add your `OPENAI_API_KEY`.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the application: `streamlit run main.py`
