from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class PeerChallenge(Base):
    __tablename__ = "peer_challenges"
    
    id = Column(Integer, primary_key=True, index=True)
    initiated_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    challenged_user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    category = Column(String(50), nullable=False)
    difficulty_level = Column(Integer, nullable=False)
    question_count = Column(Integer, default=5)
    time_limit_minutes = Column(Integer, default=10)
    
    status = Column(String(20), default="pending")
    stakes_points = Column(Integer, default=100)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    expires_at = Column(DateTime, nullable=True)
    started_at = Column(DateTime, nullable=True)
    completed_at = Column(DateTime, nullable=True)
    
    initiator = relationship("User", foreign_keys=[initiated_by])
    challenged_user = relationship("User", foreign_keys=[challenged_user_id])
    responses = relationship("PeerChallengeResponse", back_populates="challenge", cascade="all, delete-orphan")

class PeerChallengeResponse(Base):
    __tablename__ = "peer_challenge_responses"
    
    id = Column(Integer, primary_key=True, index=True)
    challenge_id = Column(Integer, ForeignKey("peer_challenges.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    score = Column(Integer, default=0)
    total_points = Column(Integer, default=0)
    time_spent_seconds = Column(Integer, default=0)
    
    is_completed = Column(Boolean, default=False)
    started_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime, nullable=True)
    
    challenge = relationship("PeerChallenge", back_populates="responses")
    user = relationship("User")