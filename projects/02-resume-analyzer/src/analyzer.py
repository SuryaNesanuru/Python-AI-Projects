import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MODEL = os.getenv("LLM_MODEL", "gpt-4-turbo-preview")

def analyze_resume(resume_text: str) -> dict:
    """Analyzes resume text using OpenAI and returns a JSON report."""
    prompt = f"""
    You are a professional hiring manager and career coach.
    Analyze the following resume text:
    
    {resume_text}
    
    Provide a detailed evaluation in JSON format with the following keys:
    - "score": An integer from 0-100.
    - "summary": A brief professional summary of the candidate's profile.
    - "improvement_areas": A list of specific areas for improvement.
    - "rewritten_bullets": A dictionary where keys are original weak bullet points and values are high-impact versions.
    
    Ensure the output is ONLY valid JSON.
    """

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a professional resume reviewer agent."},
            {"role": "user", "content": prompt}
        ],
        response_format={"type": "json_object"}
    )

    result = json.loads(response.choices[0].message.content)
    return result
