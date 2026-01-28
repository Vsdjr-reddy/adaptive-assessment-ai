from fastapi import APIRouter
from pydantic import BaseModel
from app.services.ai_service import generate_mcqs

router = APIRouter()

class AIGenerateRequest(BaseModel):
    concepts: list[str]

@router.post("/ai-generate")
def ai_generate(req: AIGenerateRequest):
    return {
        "status": "success",
        "questions": generate_mcqs(req.concepts)
    }