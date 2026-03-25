import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

def analyze_resume_with_ai(text):
    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    # ✅ prompt INSIDE function
    prompt = f"""
You are an ATS system.

Compare the resume with the job description and return:

Match Score: (out of 100)

Matching Skills:
- ...

Missing Skills:
- ...

Suggestions to improve match:
- ...

Resume + Job Description:
{text[:3000]}
"""

    data = {
        "model": "meta-llama/llama-3-8b-instruct",
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(url, headers=headers, json=data)
    result = response.json()

    if "choices" in result:
        return result["choices"][0]["message"]["content"]
    else:
        return f"API Error: {result}"