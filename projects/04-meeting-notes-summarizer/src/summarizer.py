import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MODEL = os.getenv("LLM_MODEL", "gpt-4-turbo-preview")

def summarize_meeting(transcript: str) -> dict:
    """Summarizes meeting transcript and extracts action items/decisions."""
    prompt = f"""
    You are an expert executive assistant.
    Summarize the following meeting transcript accurately:
    
    {transcript}
    
    Provide the output in JSON format with these exact keys:
    - "summary": A 2-3 paragraph summary of the meeting.
    - "action_items": A list of clear, actionable tasks identified.
    - "key_decisions": A list of important decisions made during the meeting.
    
    Ensure the output is ONLY valid JSON.
    """

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a professional meeting summarizer agent."},
            {"role": "user", "content": prompt}
        ],
        response_format={"type": "json_object"}
    )

    result = json.loads(response.choices[0].message.content)
    return result
