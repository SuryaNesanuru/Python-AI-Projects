import os
import json
from openai import AsyncOpenAI
from dotenv import load_dotenv
from src.models import ReviewReport, ReviewResponse

load_dotenv()

client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MODEL = os.getenv("LLM_MODEL", "gpt-4-turbo-preview")

async def review_code(code: str, filename: str) -> ReviewResponse:
    prompt = f"""
    You are a senior software architect and security expert.
    Review the following code file: {filename}
    
    Code:
    ```
    {code}
    ```
    
    Provide a detailed review in JSON format matching this structure:
    {{
        "summary": "Overall summary",
        "improvements": [
            {{
                "line_number": 10,
                "suggestion": "Better way to do X",
                "reasoning": "Explain why"
            }}
        ],
        "complexity_warnings": [
            {{
                "metric": "Cyclomatic Complexity",
                "value": 15,
                "warning": "Method is too complex"
            }}
        ],
        "score": 85
    }}
    
    Ensure the output is ONLY the JSON object.
    """

    response = await client.chat.completions.create(
        model=MODEL,
        messages=[
            {{"role": "system", "content": "You are a helpful code review agent."}},
            {{"role": "user", "content": prompt}}
        ],
        response_format={{"type": "json_object"}}
    )

    result_json = json.loads(response.choices[0].message.content)
    report = ReviewReport(**result_json)
    
    return ReviewResponse(filename=filename, report=report)
