"""
EDUMap FastAPI application entrypoint.

Run with:
    uvicorn main:app --reload --port 8000
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config import settings
from database import check_connection
import routes_auth
import routes_profile
import routes_roadmap
import routes_chatbot
import routes_files

app = FastAPI(
    title="EDUMap API",
    description="AI-Powered Educational Roadmap Builder backend",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(routes_auth.router)
app.include_router(routes_profile.router)
app.include_router(routes_roadmap.router)
app.include_router(routes_chatbot.router)
app.include_router(routes_files.router)


@app.get("/", tags=["Health"])
def root():
    return {"message": "EDUMap API is running"}


@app.get("/health", tags=["Health"])
def health():
    return {"api": "ok", "mongodb": "ok" if check_connection() else "unreachable"}
