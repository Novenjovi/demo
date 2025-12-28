from sqlalchemy import Column, Integer, String, Text, Float, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Question(Base):
    __tablename__ = "questions"
    
    id = Column(Integer, primary_key=True, index=True)
    category = Column(String(50), index=True, nullable=False)
    difficulty_level = Column(Integer, default=2, nullable=False)
    
    question_text = Column(Text, nullable=False)
    option_a = Column(Text, nullable=False)
    option_b = Column(Text, nullable=False)
    option_c = Column(Text, nullable=False)
    option_d = Column(Text, nullable=False)
    correct_answer = Column(String(1), nullable=False)
    explanation = Column(Text, nullable=True)
    
    time_limit_seconds = Column(Integer, default=120)
    
    success_rate = Column(Float, default=0.5)
    attempts_count = Column(Integer, default=0)
    correct_attempts = Column(Integer, default=0)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    quiz_questions = relationship("QuizQuestion", back_populates="question", cascade="all, delete-orphan")
    attempt_answers = relationship("QuestionAttemptAnswer", back_populates="question", cascade="all, delete-orphan")