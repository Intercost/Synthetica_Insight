from pydantic import BaseModel
from typing import List, Optional

class UserBase(BaseModel):
    username: str
    email: str

class UserCreate(UserBase):
    pass # For simplicity, no password here yet

class User(UserBase):
    id: int
    preferences: List[str] = []

    class Config:
        from_attributes = True # updated from orm_mode=True for Pydantic v2

class UserPreferencesUpdate(BaseModel):
    preferences: List[str]
