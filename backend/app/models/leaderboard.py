from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Index
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Leaderboard(Base):
    __tablename__ = "leaderboards"
    __table_args__ = (
        Index('idx_user_category', 'user_id', 'category'),
        Index('idx_category_rank', 'category', 'rank'),
    )
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    category = Column(String(50), nullable=False)
    
    rank = Column(Integer, default=0)
    total_points = Column(Integer, default=0)
    quizzes_completed = Column(Integer, default=0)
    average_score = Column(Integer, default=0)
    
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    user = relationship("User")