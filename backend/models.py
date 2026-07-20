"""
Pydantic schemas used for request/response validation across the API.
"""
from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, EmailStr, Field


# ---------- Auth ----------

class UserRegister(BaseModel):
    name: str
    email: EmailStr
    password: str = Field(min_length=6)


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserOut(BaseModel):
    id: str
    name: str
    email: EmailStr


# ---------- Profile ----------

class ProfileIn(BaseModel):
    education_level: str
    field_of_interest: str
    skills: List[str] = []
    career_goal: str
    strengths: Optional[str] = None
    weaknesses: Optional[str] = None
    preferred_learning_style: Optional[str] = None
    time_commitment_hours_per_week: Optional[int] = None


class ProfileOut(ProfileIn):
    user_id: str
    updated_at: datetime


# ---------- Roadmap ----------

class RoadmapRequest(BaseModel):
    additional_notes: Optional[str] = None


class RoadmapOut(BaseModel):
    user_id: str
    content: str
    created_at: datetime


# ---------- Chatbot ----------

class ChatMessageIn(BaseModel):
    message: str


class ChatMessageOut(BaseModel):
    role: str  # "user" or "assistant"
    content: str
    timestamp: datetime


class ChatHistoryOut(BaseModel):
    user_id: str
    messages: List[ChatMessageOut]


# ---------- Files ----------

class FileOut(BaseModel):
    file_id: str
    filename: str
    uploaded_at: datetime
