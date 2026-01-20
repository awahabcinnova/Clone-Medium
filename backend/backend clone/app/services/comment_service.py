from sqlalchemy.orm import Session, joinedload
from sqlalchemy import and_
from datetime import datetime, timezone
from app.models.comment import Comment
from app.models.user import User
from app.schemas.comment import CommentCreate, CommentUpdate
from typing import Optional, List


class CommentService:
    @staticmethod
    def get_comment_by_id(db: Session, comment_id: int) -> Optional[Comment]:
        return db.query(Comment).options(joinedload(
            Comment.author)).filter(Comment.id == comment_id).first()

    @staticmethod
    def create_comment(db: Session, comment_create: CommentCreate, author_id: int) -> Comment:
        db_comment = Comment(
            content=comment_create.content,
            author_id=author_id,
            post_id=comment_create.post_id,
            parent_id=comment_create.parent_id,
        )
        db.add(db_comment)
        db.commit()
        db.refresh(db_comment)
        return db_comment

    @staticmethod
    def update_comment(db: Session, comment_id: int, comment_update: CommentUpdate, author_id: int) -> Optional[Comment]:
        db_comment = db.query(Comment).filter(Comment.id == comment_id).first()
        if not db_comment or db_comment.author_id != author_id:
            return None
        db_comment.content = comment_update.content
        db_comment.updated_at = datetime.now(timezone.utc)
        db.add(db_comment)
        db.commit()
        db.refresh(db_comment)

        return db_comment

    @staticmethod
    def delete_comment(db: Session, comment_id: int, author_id: int) -> bool:
        db_comment = db.query(Comment).filter(Comment.id == comment_id).first()
        if not db_comment or db_comment.author_id != author_id:
            return False
        db.delete(db_comment)
        db.commit()

        return True

    @staticmethod
    def get_post_comments(db: Session, post_id: int) -> List[Comment]:
        comments = db.query(Comment).options(joinedload(Comment.author)).filter(
            and_(Comment.post_id == post_id, Comment.parent_id == None)).order_by(Comment.created_at.desc()).all()
        return comments

    @staticmethod
    def get_comment_replies(db: Session, parent_id: int) -> List[Comment]:
        replies = db.query(Comment).options(joinedload(Comment.author)).filter(
            Comment.parent_id == parent_id).order_by(Comment.created_at.asc()).all()
        return replies

    @staticmethod
    def get_user_comments(db: Session, author_id: int) -> List[Comment]:
        comments = db.query(Comment).options(joinedload(Comment.post)).filter(
            Comment.author_id == author_id).order_by(Comment.created_at.desc()).all()
        return comments

    @staticmethod
    def _enrich_comment_with_author(comment: Comment) -> dict:
        return {
            "id": comment.id,
            "content": comment.content,
            "post_id": comment.post_id,
            "parent_id": comment.parent_id,
            "author_id": comment.author_id,
            "author_name": comment.author.full_name if comment.author else None,
            "created_at": comment.created_at.isoformat() if comment.created_at else None,
            "updated_at": comment.updated_at.isoformat() if comment.updated_at else None
        }

    @staticmethod
    def _enrich_comment_with_replies(comment: Comment) -> dict:
        comment_dict = {
            "id": comment.id,
            "content": comment.content,
            "post_id": comment.post_id,
            "parent_id": comment.parent_id,
            "author_id": comment.author_id,
            "author_name": comment.author.full_name if comment.author else None,
            "created_at": comment.created_at.isoformat() if comment.created_at else None,
            "updated_at": comment.updated_at.isoformat() if comment.updated_at else None,
            "replies": []
        }

        replies_list = getattr(comment, 'replies_list', [])
        for reply in replies_list:
            comment_dict["replies"].append(
                CommentService._enrich_comment_with_replies(reply))

        return comment_dict

    @staticmethod
    def _enrich_comments_with_replies(comments: List[Comment]) -> List[dict]:
        result = []
        for comment in comments:
            result.append(CommentService._enrich_comment_with_replies(comment))
        return result

    @staticmethod
    def get_post_comments_with_replies(db: Session, post_id: int) -> List[dict]:
        all_comments = db.query(Comment).options(
            joinedload(Comment.author)
        ).filter(
            Comment.post_id == post_id
        ).order_by(Comment.created_at.asc()).all()

        comment_dict = {comment.id: comment for comment in all_comments}

        for comment in all_comments:
            if comment.parent_id and comment.parent_id in comment_dict:
                parent = comment_dict[comment.parent_id]
                if not hasattr(parent, 'replies_list'):
                    parent.replies_list = []
                parent.replies_list.append(comment)
        top_level_comments = [
            comment for comment in all_comments if comment.parent_id is None]
        top_level_comments.sort(key=lambda x: x.created_at, reverse=True)

        return CommentService._enrich_comments_with_replies(top_level_comments)
