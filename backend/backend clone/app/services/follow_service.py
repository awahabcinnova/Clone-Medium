from sqlalchemy.orm import Session, joinedload
from sqlalchemy import and_
from datetime import datetime, timezone
from app.models.follow import Follow
from app.models.user import User
from typing import Optional, List, Tuple
import hashlib
import json
import pickle


class FollowService:
    @staticmethod
    def get_follow(db: Session, follower_id: int, followed_id: int) -> Optional[Follow]:
        return db.query(Follow).filter(
            and_(Follow.follower_id == follower_id,
                 Follow.followed_id == followed_id)
        ).first()

    @staticmethod
    def follow_user(db: Session, follower_id: int, followed_id: int) -> Optional[Follow]:
        """Follow a user with proper locking to prevent race conditions"""
        if follower_id == followed_id:
            raise ValueError("Cannot follow yourself")

        try:
            follower = db.query(User).filter(
                User.id == follower_id).with_for_update(nowait=True).first()
            followed = db.query(User).filter(
                User.id == followed_id).with_for_update(nowait=True).first()

            if not follower:
                raise ValueError("Follower user not found")
            if not followed:
                raise ValueError("Followed user not found")

            existing_follow = db.query(Follow).filter(
                and_(Follow.follower_id == follower_id,
                     Follow.followed_id == followed_id)
            ).first()

            if existing_follow:
                raise ValueError("Already following this user")

            db_follow = Follow(follower_id=follower_id,
                               followed_id=followed_id)
            db.add(db_follow)

            db.query(User).filter(User.id == follower_id).update(
                {User.following_count: User.following_count + 1},
                synchronize_session=False
            )
            db.query(User).filter(User.id == followed_id).update(
                {User.followers_count: User.followers_count + 1},
                synchronize_session=False
            )

            db.commit()
            db.refresh(db_follow)

            return db_follow

        except Exception:
            db.rollback()
            raise

    @staticmethod
    def unfollow_user(db: Session, follower_id: int, followed_id: int) -> bool:
        """Unfollow a user with proper locking to prevent race conditions"""
        try:
            follower = db.query(User).filter(
                User.id == follower_id).with_for_update(nowait=True).first()
            followed = db.query(User).filter(
                User.id == followed_id).with_for_update(nowait=True).first()

            if not follower:
                raise ValueError("Follower user not found")
            if not followed:
                raise ValueError("Followed user not found")

            db_follow = db.query(Follow).filter(
                and_(Follow.follower_id == follower_id,
                     Follow.followed_id == followed_id)
            ).with_for_update().first()

            if not db_follow:
                raise ValueError("Not following this user")

            db.delete(db_follow)

            db.query(User).filter(User.id == follower_id).update(
                {User.following_count: User.following_count - 1},
                synchronize_session=False
            )
            db.query(User).filter(User.id == followed_id).update(
                {User.followers_count: User.followers_count - 1},
                synchronize_session=False
            )

            db.commit()

            return True

        except Exception:
            db.rollback()
            raise

    @staticmethod
    def get_followers(db: Session, user_id: int, skip: int = 0, limit: int = 50) -> Tuple[List[Follow], int]:
        follows = db.query(Follow).options(joinedload(
            Follow.follower)).filter(Follow.followed_id == user_id).order_by(
            Follow.created_at.desc()).offset(skip).limit(limit).all()
        total = db.query(Follow).filter(Follow.followed_id == user_id).count()
        return follows, total

    @staticmethod
    def get_following(db: Session, user_id: int) -> List[Follow]:
        follows = db.query(Follow).options(joinedload(
            Follow.followed)).filter(Follow.follower_id == user_id).order_by(
            Follow.created_at.desc()).all()
        return follows

    @staticmethod
    def is_following(db: Session, follower_id: int, followed_id: int) -> bool:
        return db.query(Follow).filter(
            and_(Follow.follower_id == follower_id,
                 Follow.followed_id == followed_id)
        ).first() is not None
