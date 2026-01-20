from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List
from datetime import datetime


class CommentBase(BaseModel):
    content: str = Field(..., min_length=1, max_length=5000)
    post_id: int
    parent_id: Optional[int] = None


class CommentCreate(CommentBase):
    pass


class CommentUpdate(BaseModel):
    content: str = Field(..., min_length=1, max_length=5000)


class CommentResponse(BaseModel):
    id: int
    content: str
    post_id: int
    parent_id: Optional[int]
    author_id: int
    author_name: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class CommentWithRepliesResponse(BaseModel):
    id: int
    content: str
    post_id: int
    parent_id: Optional[int]
    author_id: int
    author_name: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    replies: List["CommentWithRepliesResponse"] = Field(default_factory=list)

    model_config = ConfigDict(from_attributes=True)


CommentWithRepliesResponse.model_rebuild()


class PostCommentsResponse(BaseModel):
    post_id: int
    comments: List[CommentWithRepliesResponse] = Field(default_factory=list)
    total_comments: int = 0

    model_config = ConfigDict(from_attributes=True)
