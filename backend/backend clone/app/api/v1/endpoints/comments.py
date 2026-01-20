from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.api.dependencies import get_current_user
from app.models.user import User
from app.schemas.comment import CommentCreate, CommentUpdate, CommentResponse, PostCommentsResponse
from app.services.comment_service import CommentService
from typing import List


router = APIRouter(prefix="/comments", tags=["comments"])


@router.post("", response_model=CommentResponse, status_code=status.HTTP_201_CREATED)
async def create_comment(
    comment: CommentCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    db_comment = CommentService.create_comment(db, comment, current_user.id)
    db.refresh(db_comment)
    return {**CommentService._enrich_comment_with_author(db_comment)}


@router.get("/post/{post_id}/all", response_model=PostCommentsResponse)
async def get_post_comments_with_replies(
    post_id: int,
    db: Session = Depends(get_db)
):
    """Get all comments with replies for a post"""
    comments = CommentService.get_post_comments_with_replies(db, post_id)
    total = len(comments)
    return PostCommentsResponse(
        post_id=post_id,
        comments=comments,
        total_comments=total
    )


@router.put("/{comment_id}", response_model=CommentResponse)
async def update_comment(
    comment_id: int,
    comment: CommentUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    updated_comment = CommentService.update_comment(
        db, comment_id, comment, current_user.id)
    if not updated_comment:
        raise HTTPException(
            status_code=404, detail="Comment not found or unauthorized")
    db.refresh(updated_comment)
    return {**CommentService._enrich_comment_with_author(updated_comment)}


@router.delete("/{comment_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_comment(
    comment_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    success = CommentService.delete_comment(db, comment_id, current_user.id)
    if not success:
        raise HTTPException(
            status_code=404, detail="Comment not found or unauthorized")
