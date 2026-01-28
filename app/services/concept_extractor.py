from openai import OpenAI
import os
import json
import re
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

def extract_concepts(question: str) -> list[str]:
    prompt = f"""
You are an expert physics educator.

TASK:
Given a physics question, identify the CORE physics concepts required to answer it.

RULES:
- Return ONLY a valid JSON list
- Each item must be a concise concept name
- Use standard physics terminology
- Do NOT include explanations
- Do NOT include numbering
- Do NOT include extra text

OUTPUT FORMAT:
[
  "Concept 1",
  "Concept 2"
]

QUESTION:
{question}
"""

    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )

    raw = response.choices[0].message.content.strip()

    # 🔒 Safe JSON extraction
    match = re.search(r"\[.*\]", raw, re.DOTALL)
    if not match:
        raise ValueError("No JSON list found in AI response")

    return json.loads(match.group(0))
