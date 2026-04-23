from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models, schemas, auth
from database import get_db

router = APIRouter()

@router.get("/", response_model=List[schemas.GameOut])
def get_games(db: Session = Depends(get_db)):
    return db.query(models.Game).all()

@router.get("/{game_id}/questions", response_model=List[schemas.QuestionOut])
def get_questions(game_id: int, db: Session = Depends(get_db)):
    game = db.query(models.Game).filter(models.Game.id == game_id).first()
    if not game:
        raise HTTPException(status_code=404, detail="Game not found")
    return db.query(models.Question).filter(models.Question.game_id == game_id).all()

@router.post("/submit", response_model=schemas.AnswerResult)
def submit_answer(
    data: schemas.AnswerSubmit, 
    current_user: models.User = Depends(auth.get_current_user), 
    db: Session = Depends(get_db)
):
    question = db.query(models.Question).filter(models.Question.id == data.question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
        
    correct = (question.correct_answer.lower() == data.answer.lower())
    
    if correct:
        # Give points
        current_user.total_points += 10
        
        # Log progress or update score (simplified here)
        progress = db.query(models.UserProgress).filter(
            models.UserProgress.user_id == current_user.id,
            models.UserProgress.game_id == question.game_id
        ).first()
        
        if progress:
            progress.score += 10
        else:
            progress = models.UserProgress(
                user_id=current_user.id,
                game_id=question.game_id,
                score=10
            )
            db.add(progress)
            
        db.commit()
        
        return schemas.AnswerResult(correct=True, fun_fact=question.fun_fact)
    else:
        return schemas.AnswerResult(correct=False, correct_answer=question.correct_answer)
