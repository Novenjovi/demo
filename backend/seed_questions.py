import asyncio
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.orm import sessionmaker
from app.models import Question
from app.config import settings
from app.database import Base

DATABASE_URL = settings.database_url

engine = create_async_engine(DATABASE_URL, echo=False)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

async def seed_questions():
    """Seed database with 15+ sample questions"""
    
    questions_data = [
        # Logical Reasoning - Level 1
        {
            "category": "logical_reasoning",
            "difficulty_level": 1,
            "question_text": "If all roses are flowers, and all flowers have color, then roses have color. This is:",
            "option_a": "True",
            "option_b": "False",
            "option_c": "Cannot be determined",
            "option_d": "Partially true",
            "correct_answer": "A",
            "explanation": "This follows basic logical deduction rules."
        },
        {
            "category": "logical_reasoning",
            "difficulty_level": 1,
            "question_text": "A deck has 52 cards. Probability of drawing a heart:",
            "option_a": "1/4",
            "option_b": "1/13",
            "option_c": "1/26",
            "option_d": "1/52",
            "correct_answer": "A",
            "explanation": "There are 13 hearts in 52 cards = 13/52 = 1/4"
        },
        # Logical Reasoning - Level 2
        {
            "category": "logical_reasoning",
            "difficulty_level": 2,
            "question_text": "If neither A nor B is true, but C and D are true, which is false?",
            "option_a": "(A or B) or (C and D)",
            "option_b": "(A and B) or (C and D)",
            "option_c": "(A or C) and (B or D)",
            "option_d": "None",
            "correct_answer": "A",
            "explanation": "Complex logical reasoning."
        },
        # Logical Reasoning - Level 3
        {
            "category": "logical_reasoning",
            "difficulty_level": 3,
            "question_text": "In sequence: 2, 5, 10, 17, 26, ?, what comes next?",
            "option_a": "35",
            "option_b": "37",
            "option_c": "39",
            "option_d": "41",
            "correct_answer": "B",
            "explanation": "Pattern: +3, +5, +7, +9, +11. Next: 26+11=37"
        },
        # Quantitative Analysis - Level 1
        {
            "category": "quantitative_analysis",
            "difficulty_level": 1,
            "question_text": "What is 15% of 200?",
            "option_a": "20",
            "option_b": "25",
            "option_c": "30",
            "option_d": "35",
            "correct_answer": "C",
            "explanation": "15/100 × 200 = 30"
        },
        {
            "category": "quantitative_analysis",
            "difficulty_level": 1,
            "question_text": "If x + 5 = 12, then x =",
            "option_a": "5",
            "option_b": "7",
            "option_c": "8",
            "option_d": "10",
            "correct_answer": "B",
            "explanation": "x = 12 - 5 = 7"
        },
        # Quantitative Analysis - Level 2
        {
            "category": "quantitative_analysis",
            "difficulty_level": 2,
            "question_text": "Train travels 120 km in 2 hours. Average speed:",
            "option_a": "40 km/h",
            "option_b": "50 km/h",
            "option_c": "60 km/h",
            "option_d": "80 km/h",
            "correct_answer": "C",
            "explanation": "Speed = 120/2 = 60 km/h"
        },
        {
            "category": "quantitative_analysis",
            "difficulty_level": 2,
            "question_text": "If 2x + 3 = 11, then x =",
            "option_a": "2",
            "option_b": "3",
            "option_c": "4",
            "option_d": "5",
            "correct_answer": "C",
            "explanation": "2x = 8, x = 4"
        },
        # Quantitative Analysis - Level 3
        {
            "category": "quantitative_analysis",
            "difficulty_level": 3,
            "question_text": "If a² + b² = 25 and a = 3, what is b?",
            "option_a": "2",
            "option_b": "4",
            "option_c": "5",
            "option_d": "6",
            "correct_answer": "B",
            "explanation": "9 + b² = 25, b² = 16, b = 4"
        },
        # Verbal Training - Level 1
        {
            "category": "verbal_training",
            "difficulty_level": 1,
            "question_text": "Antonym of 'Happy':",
            "option_a": "Sad",
            "option_b": "Angry",
            "option_c": "Tired",
            "option_d": "Confused",
            "correct_answer": "A",
            "explanation": "Sad is opposite of happy."
        },
        {
            "category": "verbal_training",
            "difficulty_level": 1,
            "question_text": "Which word is spelled correctly?",
            "option_a": "Occassion",
            "option_b": "Occasion",
            "option_c": "Ocasion",
            "option_d": "Occation",
            "correct_answer": "B",
            "explanation": "Correct spelling: Occasion"
        },
        # Verbal Training - Level 2
        {
            "category": "verbal_training",
            "difficulty_level": 2,
            "question_text": "'Meticulous' means:",
            "option_a": "Careless",
            "option_b": "Extremely careful",
            "option_c": "Fast",
            "option_d": "Slow",
            "correct_answer": "B",
            "explanation": "Meticulous = showing great attention to detail"
        },
        {
            "category": "verbal_training",
            "difficulty_level": 2,
            "question_text": "Cat is to Kitten as Dog is to:",
            "option_a": "Puppy",
            "option_b": "Pup",
            "option_c": "Young",
            "option_d": "Canine",
            "correct_answer": "A",
            "explanation": "Puppy is young dog, Kitten is young cat"
        },
        # Verbal Training - Level 3
        {
            "category": "verbal_training",
            "difficulty_level": 3,
            "question_text": "Which is grammatically correct?",
            "option_a": "Neither of the students have completed their work",
            "option_b": "Neither of the students has completed their work",
            "option_c": "Both are correct",
            "option_d": "None are correct",
            "correct_answer": "B",
            "explanation": "'Neither' is singular, takes 'has'"
        },
    ]
    
    async with AsyncSessionLocal() as session:
        for q_data in questions_data:
            question = Question(**q_data)
            session.add(question)
        
        await session.commit()
        print(f"✅ Inserted {len(questions_data)} sample questions")

if __name__ == "__main__":
    asyncio.run(seed_questions())