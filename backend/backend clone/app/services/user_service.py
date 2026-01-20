from sqlalchemy.orm import Session
from sqlalchemy import and_
from datetime import datetime, timezone
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from app.core.security import get_password_hash, verify_password
from typing import Optional
import secrets


class UserService:
    @staticmethod
    def get_user_by_id(db: Session, user_id: int) -> Optional[User]:
        return db.query(User).filter(User.id == user_id).first()

    @staticmethod
    def get_user_by_username(db: Session, username: str) -> Optional[User]:
        return db.query(User).filter(User.username == username).first()

    @staticmethod
    def get_user_by_email(db: Session, email: str) -> Optional[User]:
        return db.query(User).filter(User.email == email).first()

    @staticmethod
    def create_user(db: Session, user_create: UserCreate) -> User:
        if db.query(User).filter(User.username == user_create.username).first():
            raise ValueError("Username already exists")
        if db.query(User).filter(User.email == user_create.email).first():
            raise ValueError("Email already exists")
        db_user = User(
            username=user_create.username,
            email=user_create.email,
            full_name=user_create.full_name,
            hashed_password=get_password_hash(user_create.password),
            is_active=True,
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user

    @staticmethod
    def update_user(db: Session, user_id: int, user_update: UserUpdate) -> Optional[User]:
        db_user = db.query(User).filter(User.id == user_id).first()
        if not db_user:
            return None
        update_data = user_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_user, key, value)
        db_user.updated_at = datetime.now(timezone.utc)
        db.commit()
        db.refresh(db_user)
        return db_user

    @staticmethod
    def delete_user(db: Session, user_id: int) -> bool:
        db_user = db.query(User).filter(User.id == user_id).first()
        if not db_user:
            return False
        db.delete(db_user)
        db.commit()
        return True

    @staticmethod
    def authenticate_user(db: Session, email: str, password: str) -> Optional[User]:
        user = db.query(User).filter(User.email == email).first()
        if not user or not verify_password(password, user.hashed_password):
            return None
        return user

    @staticmethod
    def list_users(db: Session) -> list[User]:
        users = db.query(User).order_by(User.created_at.desc()).all()
        return users

    @staticmethod
    def update_last_login(db: Session, user_id: int) -> None:
        db_user = db.query(User).filter(User.id == user_id).first()
        if db_user:
            db_user.last_login = datetime.now(timezone.utc)
            db.commit()

    @staticmethod
    def get_or_create_oauth_user(db: Session, email: str, full_name: str, picture_url: str = None) -> User:
        user = db.query(User).filter(User.email == email).first()
        if user:
            if picture_url and not user.profile_image_url:
                user.profile_image_url = picture_url
                user.updated_at = datetime.now(timezone.utc)
                db.commit()
            return user
        username_base = email.split("@")[0]
        username = username_base
        counter = 1
        while db.query(User).filter(User.username == username).first():
            username = f"{username_base}{counter}"
            counter += 1
        db_user = User(
            username=username,
            email=email,
            full_name=full_name,
            hashed_password=get_password_hash(secrets.token_urlsafe(32)),
            is_active=True,
            oauth_provider="google",
            profile_image_url=picture_url
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
