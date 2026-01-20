from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List, TYPE_CHECKING
from datetime import datetime
from enum import Enum

if TYPE_CHECKING:
    from app.schemas.user import UserPublicResponse
    from app.schemas.comment import CommentResponse


class PostStatus(str, Enum):
    DRAFT = "draft"
    PUBLISHED = "published"
    SCHEDULED = "scheduled"


class PostBase(BaseModel):
    title: str = Field(..., min_length=5, max_length=255)
    content: str = Field(..., min_length=10)
    excerpt: Optional[str] = Field(None, max_length=500)
    featured_image_url: Optional[str] = Field(None, max_length=500)


class PostCreate(PostBase):
    status: PostStatus = PostStatus.DRAFT
    scheduled_publish_time: Optional[datetime] = None


class PostUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=5, max_length=255)
    content: Optional[str] = Field(None, min_length=10)
    excerpt: Optional[str] = Field(None, max_length=500)
    featured_image_url: Optional[str] = Field(None, max_length=500)
    status: Optional[PostStatus] = None
    scheduled_publish_time: Optional[datetime] = None


class PostResponse(PostBase):
    id: int
    status: PostStatus
    author_id: int
    views_count: int
    scheduled_publish_time: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    published_at: Optional[datetime]

    model_config = ConfigDict(from_attributes=True)


class PostDetailResponse(PostResponse):
    author: "UserPublicResponse"
    comments_count: Optional[int] = 0

    model_config = ConfigDict(from_attributes=True)


class PostListResponse(BaseModel):
    id: int
    title: str
    excerpt: Optional[str]
    featured_image_url: Optional[str]
    status: PostStatus
    author_id: int
    views_count: int
    created_at: datetime
    published_at: Optional[datetime]

    model_config = ConfigDict(from_attributes=True)


class PostWithDetailsResponse(PostListResponse):
    author: "UserPublicResponse"
    comments: List["CommentResponse"]
    comments_count: Optional[int] = None

    model_config = ConfigDict(from_attributes=True)
