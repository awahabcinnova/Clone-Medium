from pydantic import BaseModel, ConfigDict
from typing import TYPE_CHECKING
from datetime import datetime

if TYPE_CHECKING:
    from app.schemas.user import UserPublicResponse


class FollowBase(BaseModel):
    followed_id: int


class FollowCreate(FollowBase):
    pass


class FollowResponse(FollowBase):
    id: int
    follower_id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class FollowListResponse(BaseModel):
    id: int
    follower_id: int
    followed_id: int
    followed: "UserPublicResponse"
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
