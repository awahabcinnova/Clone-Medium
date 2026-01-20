from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.api.dependencies import get_current_user
from app.models.user import User
from app.models.post import Post
from app.models.comment import Comment
from app.schemas.post import PostCreate, PostUpdate, PostResponse, PostListResponse
from app.schemas.comment import CommentResponse
from app.services.post_service import PostService
from typing import List

router = APIRouter(prefix="/posts", tags=["posts"])


@router.post("", response_model=PostResponse, status_code=status.HTTP_201_CREATED)
async def create_post(
    post: PostCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    db_post = PostService.create_post(db, post, current_user.id)
    return db_post


@router.get("/home")
async def get_home_feed(
    db: Session = Depends(get_db)
):
    """Endpoint that returns all published posts"""
    posts = PostService.get_published_posts(db)
    enriched = PostService._enrich_posts_with_comment_counts(db, posts)
    return enriched


@router.get("/drafts")
async def get_drafts(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    posts = PostService.get_user_drafts(db, current_user.id)
    enriched = PostService._enrich_posts_with_comment_counts(db, posts)
    return enriched


@router.get("/{post_id}")
async def get_post(post_id: int, db: Session = Depends(get_db)):
    post = PostService.get_post_by_id(db, post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    PostService.increment_view_count(db, post_id)
    comment_count = db.query(Comment).filter(
        Comment.post_id == post_id).count()
    post_dict = PostResponse.model_validate(post).model_dump()
    post_dict['author_full_name'] = post.author.full_name if post.author else None
    post_dict['comments_count'] = comment_count
    return post_dict


@router.get("/user/{author_id}")
async def get_user_posts(
    author_id: int,
    db: Session = Depends(get_db)
):
    posts = PostService.get_user_published_posts(db, author_id)
    enriched = PostService._enrich_posts_with_comment_counts(db, posts)
    return enriched


@router.put("/{post_id}", response_model=PostResponse)
async def update_post(
    post_id: int,
    post: PostUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    updated_post = PostService.update_post(db, post_id, post, current_user.id)
    if not updated_post:
        raise HTTPException(
            status_code=404, detail="Post not found or unauthorized")
    return updated_post


@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_post(
    post_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    success = PostService.delete_post(db, post_id, current_user.id)
    if not success:
        raise HTTPException(
            status_code=404, detail="Post not found or unauthorized")
