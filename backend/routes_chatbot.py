"""
Conversational chatbot endpoint. Uses stored chat history as memory and
grounds responses in the user's profile, roadmap, and most recently
uploaded document (if any).
"""
from datetime import datetime
from fastapi import APIRouter, Depends

from database import chats_collection, profiles_collection, roadmaps_collection, files_collection
from models import ChatMessageIn, ChatHistoryOut
from auth import get_current_user
from openai_service import chat_with_bot

router = APIRouter(prefix="/chatbot", tags=["Chatbot"])


@router.post("/message", response_model=ChatHistoryOut)
def send_message(payload: ChatMessageIn, current_user: dict = Depends(get_current_user)):
    user_id = current_user["id"]

    chat_doc = chats_collection.find_one({"user_id": user_id}) or {"user_id": user_id, "messages": []}
    history = chat_doc["messages"]

    profile = profiles_collection.find_one({"user_id": user_id})
    roadmap_doc = roadmaps_collection.find_one({"user_id": user_id})
    latest_file = files_collection.find_one({"user_id": user_id}, sort=[("uploaded_at", -1)])

    reply = chat_with_bot(
        user_message=payload.message,
        history=history,
        profile=profile,
        roadmap=roadmap_doc["content"] if roadmap_doc else None,
        document_context=latest_file["extracted_text"] if latest_file else None,
    )

    now = datetime.utcnow()
    history.append({"role": "user", "content": payload.message, "timestamp": now})
    history.append({"role": "assistant", "content": reply, "timestamp": now})

    chats_collection.update_one(
        {"user_id": user_id}, {"$set": {"user_id": user_id, "messages": history}}, upsert=True
    )

    return ChatHistoryOut(user_id=user_id, messages=history)


@router.get("/history", response_model=ChatHistoryOut)
def get_history(current_user: dict = Depends(get_current_user)):
    chat_doc = chats_collection.find_one({"user_id": current_user["id"]})
    if not chat_doc:
        return ChatHistoryOut(user_id=current_user["id"], messages=[])
    chat_doc.pop("_id", None)
    return ChatHistoryOut(**chat_doc)


@router.delete("/history")
def clear_history(current_user: dict = Depends(get_current_user)):
    chats_collection.update_one(
        {"user_id": current_user["id"]}, {"$set": {"messages": []}}, upsert=True
    )
    return {"detail": "Chat history cleared."}
