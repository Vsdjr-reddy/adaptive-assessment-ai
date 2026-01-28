from pydantic import BaseModel
from typing import Dict, List

class Answer(BaseModel):
    question_id: str
    selected: str

class TestSubmission(BaseModel):
    student_id: str
    answers: List[Answer]
    mastery: Dict[str, float]

class DiagnosisResult(BaseModel):
    updated_mastery: Dict[str, float]
    weak_concepts: List[str]

class GeneratedTest(BaseModel):
    questions: List[dict]
