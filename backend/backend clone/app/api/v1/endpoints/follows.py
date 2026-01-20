from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.api.dependencies import get_current_user
from app.models.user import User
from app.schemas.follow import FollowResponse, FollowListResponse
from app.schemas.user import UserPublicResponse
from app.services.follow_service import FollowService
from typing import List

router = APIRouter(prefix="/follows", tags=["follows"])


@router.post("/{user_id}", response_model=FollowResponse, status_code=status.HTTP_201_CREATED)
async def follow_user(
    user_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        follow = FollowService.follow_user(db, current_user.id, user_id)
        return follow
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def unfollow_user(
    user_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        FollowService.unfollow_user(db, current_user.id, user_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{user_id}/followers", response_model=List[UserPublicResponse])
async def get_followers(
    user_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    db: Session = Depends(get_db)
):
    follows, total = FollowService.get_followers(db, user_id, skip, limit)
    return [follow.follower for follow in follows]


@router.get("/{user_id}/following", response_model=List[UserPublicResponse])
async def get_following(
    user_id: int,
    db: Session = Depends(get_db)
):
    follows = FollowService.get_following(db, user_id)
    return [follow.followed for follow in follows]


@router.get("/{user_id}/is-following/{target_user_id}")
async def is_following(
    user_id: int,
    target_user_id: int,
    db: Session = Depends(get_db)
):
    following = FollowService.is_following(db, user_id, target_user_id)
    return {"is_following": following}
