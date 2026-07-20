"""
MongoDB connection setup using PyMongo.
Exposes the database instance and collection handles used across the app.
"""
from pymongo import MongoClient
from pymongo.server_api import ServerApi
from config import settings

client = MongoClient(settings.MONGO_URI, server_api=ServerApi("1"))
db = client[settings.MONGO_DB_NAME]

# Collections
users_collection = db["users"]
profiles_collection = db["profiles"]
roadmaps_collection = db["roadmaps"]
chats_collection = db["chats"]
files_collection = db["files"]


def check_connection() -> bool:
    """Ping MongoDB to verify the connection is alive."""
    try:
        client.admin.command("ping")
        return True
    except Exception as exc:  # noqa: BLE001
        print(f"MongoDB connection failed: {exc}")
        return False
