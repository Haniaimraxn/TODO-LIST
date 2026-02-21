from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import Optional
from datetime import timedelta
from ..database.database import get_session
from ..models.user import User, UserCreate, UserRead
from ..utils.token_utils import create_access_token, get_password_hash, verify_password
from ..middleware.jwt_middleware import JWTBearer
from ..middleware.jwt_auth import get_current_user

router = APIRouter()

# OAuth2 scheme for token handling
oauth2_scheme = JWTBearer()


@router.post("/register", response_model=UserRead)
async def register(user: UserCreate, session: Session = Depends(get_session)):
    # Check if user already exists
    existing_user = session.exec(select(User).where(User.email == user.email)).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    # Validate password confirmation
    if user.password != user.password_confirm:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Passwords do not match"
        )

    # Validate password complexity (at least 8 chars with mixed case and numbers)
    password = user.password
    if len(password) < 8 or not any(c.isupper() for c in password) or \
       not any(c.islower() for c in password) or not any(c.isdigit() for c in password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Password must be at least 8 characters with mixed case and numbers"
        )

    # Create new user
    db_user = User(
        email=user.email,
        first_name=user.first_name,
        last_name=user.last_name,
        password_hash=get_password_hash(user.password),
    )
    session.add(db_user)
    session.commit()
    session.refresh(db_user)

    return db_user


@router.post("/login")
async def login(email: str, password: str, session: Session = Depends(get_session)):
    # Find user by email
    user = session.exec(select(User).where(User.email == email)).first()
    
    if not user or not verify_password(password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Create access token
    access_token_expires = timedelta(minutes=30)  # 30 min as per requirements
    access_token = create_access_token(
        data={"sub": str(user.id)},  # Use user ID as subject
        expires_delta=access_token_expires
    )

    return {
        "user": {
            "id": user.id,
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name,
        },
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": 1800  # 30 minutes in seconds
    }


@router.post("/logout")
async def logout(token: str = Depends(oauth2_scheme)):
    # In a real implementation, you might add the token to a blacklist
    # For now, we just return a success message
    return {"message": "Logged out successfully"}


@router.post("/forgot-password")
async def forgot_password(email: str):
    # In a real implementation, you would send a password reset email
    # For now, we just return a success message
    return {"message": "Password reset email sent if account exists"}


@router.post("/reset-password")
async def reset_password(reset_token: str, new_password: str):
    # In a real implementation, you would validate the reset token
    # and update the user's password
    # For now, we just return a success message
    return {"message": "Password reset successful"}


@router.get("/me", response_model=UserRead)
async def get_me(
    current_user_id: str = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Get the current authenticated user's information.
    Requires a valid JWT token in the Authorization header.
    """
    # Convert user_id from string to UUID/int as needed
    user = session.get(User, current_user_id)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return user