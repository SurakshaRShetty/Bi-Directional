from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import datetime

from app.database import get_db
from app.models.user import User
from app.models.refresh_token import RefreshToken
from app.auth.schemas import SignupRequest
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token,
    refresh_token_expiry,
)

router = APIRouter(prefix="/auth", tags=["Auth"])


# ------------------ SIGNUP ------------------
@router.post("/signup")
def signup(data: SignupRequest, db: Session = Depends(get_db)):

    if not data.email.endswith("@gmail.com"):
        raise HTTPException(
            status_code=400,
            detail="Only Gmail allowed",
        )

    existing_user = db.query(User).filter(User.email == data.email).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered",
        )

    user = User(
        name=data.name,
        email=data.email,
        password_hash=hash_password(data.password),
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return {
        "message": "User registered successfully",
        "user_id": user.id,
    }


# ------------------ LOGIN ------------------
@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):

    user = db.query(User).filter(User.email == form_data.username).first()

    if not user or not verify_password(
        form_data.password,
        user.password_hash,
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )

    access_token = create_access_token(
        {"sub": str(user.id)}
    )

    refresh_token = create_refresh_token()

    db.add(
        RefreshToken(
            user_id=user.id,
            token=refresh_token,
            expires_at=refresh_token_expiry(),
            revoked=False,
        )
    )

    db.commit()

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
    }


# ------------------ REFRESH ------------------
@router.post("/refresh")
def refresh(refresh_token: str, db: Session = Depends(get_db)):

    token_entry = db.query(RefreshToken).filter(
        RefreshToken.token == refresh_token,
        RefreshToken.revoked == False
    ).first()

    if not token_entry:
        raise HTTPException(status_code=401, detail="Invalid refresh token")

    if token_entry.expires_at < datetime.utcnow():
        raise HTTPException(status_code=401, detail="Refresh token expired")

    # revoke old token
    token_entry.revoked = True

    # generate new
    new_refresh = create_refresh_token()

    db.add(
        RefreshToken(
            user_id=token_entry.user_id,
            token=new_refresh,
            expires_at=refresh_token_expiry(),
            revoked=False,
        )
    )

    access_token = create_access_token(
        {"sub": str(token_entry.user_id)}
    )

    db.commit()

    return {
        "access_token": access_token,
        "refresh_token": new_refresh,
        "token_type": "bearer",
    }


# ------------------ LOGOUT ------------------
@router.post("/logout")
def logout(refresh_token: str, db: Session = Depends(get_db)):

    token_entry = db.query(RefreshToken).filter(
        RefreshToken.token == refresh_token
    ).first()

    if token_entry:
        token_entry.revoked = True
        db.commit()

    return {"message": "Logged out successfully"}