"""
Registration and login endpoints.
"""
from fastapi import APIRouter, HTTPException, status

from database import users_collection
from models import UserRegister, UserLogin, Token, UserOut
from auth import hash_password, verify_password, create_access_token

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def register(user: UserRegister):
    if users_collection.find_one({"email": user.email}):
        raise HTTPException(status_code=400, detail="Email already registered")

    hashed_pw = hash_password(user.password)
    result = users_collection.insert_one(
        {"name": user.name, "email": user.email, "password": hashed_pw}
    )
    return UserOut(id=str(result.inserted_id), name=user.name, email=user.email)


@router.post("/login", response_model=Token)
def login(credentials: UserLogin):
    user = users_collection.find_one({"email": credentials.email})
    if not user or not verify_password(credentials.password, user["password"]):
        raise HTTPException(status_code=401, detail="Invalid email or password")

    access_token = create_access_token(data={"sub": str(user["_id"])})
    return Token(access_token=access_token)
