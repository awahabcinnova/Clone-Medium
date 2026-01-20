from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import timedelta
from pydantic import BaseModel
from app.db.database import get_db
from app.schemas.user import UserCreate, UserLoginRequest, Token, UserResponse
from app.services.user_service import UserService
from app.core.security import create_access_token, create_refresh_token
from app.core.config import settings
from google.auth.transport import requests
from google.oauth2 import id_token
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/auth", tags=["authentication"])

class GoogleLoginRequest(BaseModel):
    token: str

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(user: UserCreate, db: Session = Depends(get_db)):
    try:
        db_user = UserService.create_user(db, user)
        return db_user
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/login", response_model=Token)
async def login(request: UserLoginRequest, db: Session = Depends(get_db)):
    user = UserService.authenticate_user(db, request.email, request.password)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    UserService.update_last_login(db, user.id)
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"user_id": user.id, "username": user.username},
        expires_delta=access_token_expires
    )
    refresh_token_expires = timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
    refresh_token = create_refresh_token(
        data={"user_id": user.id, "username": user.username},
        expires_delta=refresh_token_expires
    )
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }

async def _google_login_handler(request: GoogleLoginRequest, db: Session = Depends(get_db)):
    if not settings.GOOGLE_CLIENT_ID:
        logger.error("Google OAuth not configured - missing GOOGLE_CLIENT_ID")
        raise HTTPException(status_code=500, detail="Google OAuth not configured (missing GOOGLE_CLIENT_ID)")
    token_start = request.token[:20] if len(request.token) > 20 else request.token
    logger.info(f"Google login attempt - Token starts with: {token_start}")
    if request.token.startswith('ya29'):
        logger.error("Invalid token type - received access token (ya29...) instead of ID token (ey...)")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token type. Expected ID token (JWT), got access token. Use Google Identity Services login."
        )
    try:
        logger.info("Verifying Google token signature...")
        idinfo = id_token.verify_oauth2_token(request.token, requests.Request())
        logger.info(f"Token verified successfully. User email: {idinfo.get('email')}")
        iss = idinfo.get('iss')
        if iss not in ['accounts.google.com', 'https://accounts.google.com']:
            logger.error(f"Invalid token issuer: {iss}")
            raise ValueError(f"Invalid token issuer: {iss}")
        aud = idinfo.get('aud')
        logger.info(f"Token audience: {aud}, Expected: {settings.GOOGLE_CLIENT_ID}")
        if aud and aud != settings.GOOGLE_CLIENT_ID:
            logger.error(f"Token audience mismatch: {aud} != {settings.GOOGLE_CLIENT_ID}")
            raise ValueError(f"Token audience mismatch. Expected {settings.GOOGLE_CLIENT_ID}, got {aud}")
        email = idinfo.get("email")
        full_name = idinfo.get("name", "")
        picture_url = idinfo.get("picture", "")
        email_verified = idinfo.get("email_verified", False)
        if not email:
            logger.error("Email not provided in Google token")
            raise ValueError("Email not provided in Google token")
        if not email_verified:
            logger.warning(f"Email not verified for user: {email}")
        logger.info(f"Creating/fetching user: {email}")
        user = UserService.get_or_create_oauth_user(db, email, full_name, picture_url)
        UserService.update_last_login(db, user.id)
        logger.info(f"User {email} authenticated successfully (ID: {user.id})")
        access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"user_id": user.id, "username": user.username},
            expires_delta=access_token_expires
        )
        refresh_token_expires = timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
        refresh_token = create_refresh_token(
            data={"user_id": user.id, "username": user.username},
            expires_delta=refresh_token_expires
        )
        logger.info(f"Tokens generated for user: {email}")
        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer"
        }
    except ValueError as e:
        logger.error(f"Google token validation error: {str(e)}")
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=f"Invalid Google token: {str(e)}")
    except Exception as e:
        logger.error(f"Google token verification failed: {str(e)}", exc_info=True)
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=f"Google authentication failed: {str(e)}")

@router.post("/google", response_model=Token)
async def google_login(request: GoogleLoginRequest, db: Session = Depends(get_db)):
    return await _google_login_handler(request, db)

@router.post("/google-login", response_model=Token)
async def google_login_legacy(request: GoogleLoginRequest, db: Session = Depends(get_db)):
    return await _google_login_handler(request, db)
