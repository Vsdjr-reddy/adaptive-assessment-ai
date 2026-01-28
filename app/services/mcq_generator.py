from openai import OpenAI
import json
import os

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

def convert_to_mcq(question_text: str):
    prompt = f"""
You are a physics professor.

Convert the following question into a single high-quality multiple choice question (MCQ).

Rules:
- Exactly 4 options (A, B, C, D)
- Only ONE correct answer
- Distractors must be conceptually plausible
- Return ONLY valid JSON

Question:
"{question_text}"

Return JSON in this exact format:
{{
  "question": "",
  "options": {{
    "A": "",
    "B": "",
    "C": "",
    "D": ""
  }},
  "correct_answer": "",
  "concepts": []
}}
"""

    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.4
    )

    raw = response.choices[0].message.content.strip()
    return json.loads(raw)
def convert_question_bank_to_mcqs(questions: list[str]):
    mcqs = []
    for q in questions:
        try:
            mcq = convert_to_mcq(q)
            mcqs.append(mcq)
        except Exception as e:
            print("Failed MCQ generation:", e)
    return mcqs
