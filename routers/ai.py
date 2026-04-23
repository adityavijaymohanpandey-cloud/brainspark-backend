from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import os
from openai import OpenAI
import models, schemas, auth
from database import get_db

router = APIRouter()

@router.post("/hint", response_model=schemas.HintResponse)
def get_ai_hint(
    data: schemas.HintRequest,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db)
):
    question = db.query(models.Question).filter(models.Question.id == data.question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return schemas.HintResponse(hint="AI hints are currently unavailable.")
        
    client = OpenAI(api_key=api_key)
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are a helpful educational assistant for kids. Given a question and its correct answer, provide a small, encouraging hint without giving away the direct answer. Make it suitable for grade schoolers."},
                {"role": "user", "content": f"Question: {question.question_text}\nCorrect Answer: {question.correct_answer}"}
            ],
            max_tokens=60
        )
        hint = response.choices[0].message.content.strip()
        return schemas.HintResponse(hint=hint)
    except Exception as e:
        print(f"OpenAI API Error: {e}")
        return schemas.HintResponse(hint="Hmm, I couldn't think of a hint right now. Try your best!")
