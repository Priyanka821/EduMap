"""
Endpoints for creating, updating, and retrieving a student's profile.
"""
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException

from database import profiles_collection
from models import ProfileIn, ProfileOut
from auth import get_current_user

router = APIRouter(prefix="/profile", tags=["Profile"])


@router.put("/", response_model=ProfileOut)
def upsert_profile(profile: ProfileIn, current_user: dict = Depends(get_current_user)):
    """Create or update the current user's profile."""
    now = datetime.utcnow()
    profiles_collection.update_one(
        {"user_id": current_user["id"]},
        {"$set": {**profile.dict(), "user_id": current_user["id"], "updated_at": now}},
        upsert=True,
    )
    return ProfileOut(**profile.dict(), user_id=current_user["id"], updated_at=now)


@router.get("/")
def get_profile(current_user: dict = Depends(get_current_user)):
    profile = profiles_collection.find_one({"user_id": current_user["id"]})
    if not profile:
        return {"success": False, "detail": "Profile not found. Please create one first."}
    profile.pop("_id", None)
    return ProfileOut(**profile)
