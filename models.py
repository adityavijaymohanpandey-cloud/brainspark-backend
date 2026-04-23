from sqlalchemy import Boolean, Column, Integer, String, ForeignKey, DateTime, JSON
from sqlalchemy.orm import relationship
from database import Base
import datetime

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    password_hash = Column(String)
    is_verified = Column(Boolean, default=False)
    grade_level = Column(String, nullable=True)
    total_points = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    progress = relationship("UserProgress", back_populates="user")
    otp_verifications = relationship("OTPVerification", back_populates="user")


class OTPVerification(Base):
    __tablename__ = "otp_verifications"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    code = Column(String, index=True)
    expires_at = Column(DateTime)

    user = relationship("User", back_populates="otp_verifications")


class Game(Base):
    __tablename__ = "games"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    category = Column(String, index=True)
    description = Column(String)

    questions = relationship("Question", back_populates="game")
    progress = relationship("UserProgress", back_populates="game")


class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)
    game_id = Column(Integer, ForeignKey("games.id"))
    question_text = Column(String)
    silhouette_svg = Column(String, nullable=True) # Used for guessing games
    correct_answer = Column(String)
    difficulty = Column(String, default="easy")
    fun_fact = Column(String, nullable=True)
    options = Column(JSON, nullable=True) # E.g. for multiple choice

    game = relationship("Game", back_populates="questions")


class UserProgress(Base):
    __tablename__ = "user_progress"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    game_id = Column(Integer, ForeignKey("games.id"))
    score = Column(Integer, default=0)
    hints_used = Column(Integer, default=0)
    completed_at = Column(DateTime, default=datetime.datetime.utcnow)

    user = relationship("User", back_populates="progress")
    game = relationship("Game", back_populates="progress")
