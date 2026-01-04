from sqlalchemy.orm import Session
from . import models, schemas

def get_user(db: Session, user_id: str):
    # Assuming user_id can be either the primary key (int) or username (str)
    try:
        user_id_int = int(user_id)
        return db.query(models.User).filter(models.User.id == user_id_int).first()
    except ValueError:
        return db.query(models.User).filter(models.User.username == user_id).first()

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(username=user.username, email=user.email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def update_user_preferences(db: Session, user_id: str, preferences: list[str]):
    db_user = get_user(db, user_id)
    if db_user:
        db_user.preferences = preferences
        db.commit()
        db.refresh(db_user)
    return db_user
