"""
Thin wrapper around `requests` for calling the EDUMap FastAPI backend
from the Streamlit frontend.
"""
import os
import requests
from dotenv import load_dotenv

load_dotenv()

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")


def _headers(token: str | None = None) -> dict:
    headers = {}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def register(name: str, email: str, password: str) -> requests.Response:
    return requests.post(
        f"{BACKEND_URL}/auth/register",
        json={"name": name, "email": email, "password": password},
    )


def login(email: str, password: str) -> requests.Response:
    return requests.post(
        f"{BACKEND_URL}/auth/login",
        json={"email": email, "password": password},
    )


def get_profile(token: str) -> requests.Response:
    return requests.get(f"{BACKEND_URL}/profile/", headers=_headers(token))


def save_profile(token: str, profile: dict) -> requests.Response:
    return requests.put(f"{BACKEND_URL}/profile/", json=profile, headers=_headers(token))


def generate_roadmap(token: str, additional_notes: str = "") -> requests.Response:
    return requests.post(
        f"{BACKEND_URL}/roadmap/generate",
        json={"additional_notes": additional_notes},
        headers=_headers(token),
    )


def get_roadmap(token: str) -> requests.Response:
    return requests.get(f"{BACKEND_URL}/roadmap/", headers=_headers(token))


def send_chat_message(token: str, message: str) -> requests.Response:
    return requests.post(
        f"{BACKEND_URL}/chatbot/message",
        json={"message": message},
        headers=_headers(token),
    )


def get_chat_history(token: str) -> requests.Response:
    return requests.get(f"{BACKEND_URL}/chatbot/history", headers=_headers(token))


def clear_chat_history(token: str) -> requests.Response:
    return requests.delete(f"{BACKEND_URL}/chatbot/history", headers=_headers(token))


def upload_file(token: str, filename: str, file_bytes: bytes) -> requests.Response:
    files = {"file": (filename, file_bytes)}
    return requests.post(f"{BACKEND_URL}/files/upload", files=files, headers=_headers(token))


def list_files(token: str) -> requests.Response:
    return requests.get(f"{BACKEND_URL}/files/", headers=_headers(token))
