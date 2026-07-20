"""
Endpoints for generating and retrieving a student's personalized roadmap.
"""
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException

from database import roadmaps_collection, profiles_collection
from models import RoadmapRequest, RoadmapOut
from auth import get_current_user
from gemini_service import generate_roadmap

router = APIRouter(prefix="/roadmap", tags=["Roadmap"])


@router.post("/generate", response_model=RoadmapOut)
def create_roadmap(request: RoadmapRequest, current_user: dict = Depends(get_current_user)):
    profile = profiles_collection.find_one({"user_id": current_user["id"]})
    if not profile:
        raise HTTPException(status_code=400, detail="Please complete your profile before generating a roadmap.")

    content = generate_roadmap(profile, request.additional_notes or "")
    now = datetime.utcnow()

    roadmaps_collection.update_one(
        {"user_id": current_user["id"]},
        {"$set": {"user_id": current_user["id"], "content": content, "created_at": now}},
        upsert=True,
    )
    return RoadmapOut(user_id=current_user["id"], content=content, created_at=now)


@router.get("/")
def get_roadmap(current_user: dict = Depends(get_current_user)):
    roadmap = roadmaps_collection.find_one({"user_id": current_user["id"]})
    if not roadmap:
        return {"success": False, "detail": "No roadmap found. Generate one first."}
    roadmap.pop("_id", None)
    return RoadmapOut(**roadmap)
