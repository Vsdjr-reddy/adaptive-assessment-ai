from openai import OpenAI
import os, json, re
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

def generate_mcqs(concepts):
    prompt = f"""
Generate EXACTLY 10 MCQs based on these physics concepts:
{", ".join(concepts)}

Return STRICT JSON list:
[
 {{
  "question": "...",
  "options": ["Option A", "Option B", "Option C", "Option D"],
  "answer": "EXACT matching option text"
 }}
]

Rules:
- No markdown
- No explanation
- Options unique
"""

    res = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    text = res.choices[0].message.content
    match = re.search(r"\[.*\]", text, re.DOTALL)

    if not match:
        raise ValueError("AI returned invalid JSON")

    return json.loads(match.group(0))