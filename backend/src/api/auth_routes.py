from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import HTTPBearer
from sqlmodel import Session, select
from datetime import timedelta
import os
from pydantic import BaseModel

from ..db import get_session
from ..models.user import User
from ..services.auth_service import (
    authenticate_user, get_password_hash, create_access_token,
    ACCESS_TOKEN_EXPIRE_MINUTES
)

router = APIRouter(prefix="/auth", tags=["auth"])

security = HTTPBearer()


class UserCreateRequest(BaseModel):
    email: str
    password: str


class UserLoginRequest(BaseModel):
    email: str
    password: str


@router.post("/signup")
def signup_user(request: UserCreateRequest, session: Session = Depends(get_session)):
    """
    Create a new user account.
    """
    # Check if user already exists
    existing_user = session.exec(select(User).where(User.email == request.email)).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    # Create new user
    hashed_password = get_password_hash(request.password)
    user = User(
        email=request.email,
        password_hash=hashed_password
    )
    session.add(user)
    session.commit()
    session.refresh(user)

    # Create access token for the new user
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email, "user_id": user.id}, expires_delta=access_token_expires
    )

    return {
        "user_id": user.id,
        "email": user.email,
        "access_token": access_token,
        "token_type": "bearer"
    }


@router.post("/signin")
def signin_user(request: UserLoginRequest, session: Session = Depends(get_session)):
    """
    Authenticate user and return access token.
    """
    user = authenticate_user(session, request.email, request.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email, "user_id": user.id}, expires_delta=access_token_expires
    )

    return {
        "user_id": user.id,
        "email": user.email,
        "access_token": access_token,
        "token_type": "bearer"
    }


@router.post("/signout")
def signout_user():
    """
    Sign out user (client-side token removal is sufficient).
    """
    return {"message": "Successfully signed out"}


# Include the auth router in main app