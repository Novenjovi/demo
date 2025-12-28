from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel
from typing import List, Dict

from app.database import get_db
from app.services.ai_question_generator import ai_generator
from app.models import Question

router = APIRouter(prefix="/api/ai", tags=["ai-generation"])


class GenerateQuestionsRequest(BaseModel):
    category: str
    difficulty_level: int
    num_questions: int = 5


class GenerateQuestionsResponse(BaseModel):
    success: bool
    message: str
    questions_count: int
    questions: List[Dict]
    provider: str
    model: str


@router.post("/generate-questions", response_model=GenerateQuestionsResponse)
async def generate_questions(
    request: GenerateQuestionsRequest,
    db: AsyncSession = Depends(get_db),
):
    """Generate questions using FREE LOCAL Ollama only"""

    try:
        if request.difficulty_level not in range(1, 6):
            raise HTTPException(
                status_code=400, detail="Difficulty level must be 1-5"
            )

        if request.num_questions < 1 or request.num_questions > 10:
            raise HTTPException(
                status_code=400, detail="num_questions must be 1-10"
            )

        # Generate questions using Ollama only
        questions = await ai_generator.generate_questions_batch(
            category=request.category,
            difficulty_level=request.difficulty_level,
            num_questions=request.num_questions,
        )

        # Save to database
        for q_data in questions:
            question = Question(
                category=request.category,
                difficulty_level=request.difficulty_level,
                question_text=q_data["question_text"],
                option_a=q_data["option_a"],
                option_b=q_data["option_b"],
                option_c=q_data["option_c"],
                option_d=q_data["option_d"],
                correct_answer=q_data["correct_answer"],
                explanation=q_data.get("explanation", ""),
            )
            db.add(question)

        await db.commit()

        return {
            "success": True,
            "message": f"✅ Generated and saved {len(questions)} questions",
            "questions_count": len(questions),
            "questions": questions,
            "provider": "ollama",
            "model": ai_generator.ollama_model,
        }

    except Exception as e:
        await db.rollback()
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/status")
async def ai_status():
    """Check status of FREE LOCAL Ollama provider"""

    return {
        "provider": "ollama",
        "active": True,
        "cost": "FREE ✅",
        "message": "Using local Ollama for question generation",
        "details": {
            "type": "Local",
            "url": ai_generator.ollama_url,
            "model": ai_generator.ollama_model,
            "cost": "FREE ✅",
            "limit": "Unlimited",
            "offline": True,
        },
    }
