import whisper
import os

def transcribe_audio(audio_path: str) -> str:
    """Transcribes audio file using OpenAI Whisper (local)."""
    # Note: Use 'base' or 'turbo' for faster results on standard machines
    model = whisper.load_model("base")
    result = model.transcribe(audio_path)
    return result["text"]
