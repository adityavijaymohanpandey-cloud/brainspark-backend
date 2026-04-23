from pydantic import BaseModel, EmailStr
from typing import Optional, List, Any
import datetime

# User Schemas
class UserBase(BaseModel):
    name: str
    email: EmailStr
    grade_level: Optional[str] = None

class UserCreate(UserBase):
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserOut(UserBase):
    id: int
    is_verified: bool
    total_points: int
    created_at: datetime.datetime

    class Config:
        from_attributes = True

# Auth Schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

class OTPVerify(BaseModel):
    email: EmailStr
    code: str

# Game Schemas
class GameBase(BaseModel):
    name: str
    category: str
    description: str

class GameOut(GameBase):
    id: int

    class Config:
        from_attributes = True

class QuestionBase(BaseModel):
    question_text: str
    difficulty: str
    options: Optional[List[str]] = None
    silhouette_svg: Optional[str] = None
    fun_fact: Optional[str] = None

class QuestionOut(QuestionBase):
    id: int
    game_id: int
    # Don't send correct_answer to client!

    class Config:
        from_attributes = True

class AnswerSubmit(BaseModel):
    question_id: int
    answer: str

class AnswerResult(BaseModel):
    correct: bool
    fun_fact: Optional[str] = None
    correct_answer: Optional[str] = None # Only if they were wrong
    
class HintRequest(BaseModel):
    question_id: int
    
class HintResponse(BaseModel):
    hint: str
