from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import models, schemas, auth
from database import get_db

router = APIRouter()

@router.get("/profile", response_model=schemas.UserOut)
def get_profile(current_user: models.User = Depends(auth.get_current_user)):
    return current_user

@router.get("/progress")
def get_progress(current_user: models.User = Depends(auth.get_current_user), db: Session = Depends(get_db)):
    progress = db.query(models.UserProgress).filter(models.UserProgress.user_id == current_user.id).all()
    return progress
