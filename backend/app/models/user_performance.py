from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class UserPerformance(Base):
    __tablename__ = "user_performance"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    category = Column(String(50), nullable=False)
    
    total_attempts = Column(Integer, default=0)
    correct_attempts = Column(Integer, default=0)
    success_rate = Column(Float, default=0.0)
    
    current_difficulty_level = Column(Integer, default=2)
    difficulty_adjusted_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    average_time_per_question = Column(Integer, default=0)
    
    topics_mastered = Column(Integer, default=0)
    topics_in_progress = Column(Integer, default=0)
    
    last_attempted_at = Column(DateTime, nullable=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    user = relationship("User", back_populates="performance_data")