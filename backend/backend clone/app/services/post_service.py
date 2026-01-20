from sqlalchemy.orm import Session, joinedload
from sqlalchemy import and_, func
from datetime import datetime, timezone
from app.models.post import Post, PostStatus
from app.models.comment import Comment
from app.models.user import User
from app.schemas.post import PostCreate, PostUpdate, PostListResponse, PostResponse
from typing import Optional, List, Tuple, Dict, Any
import hashlib
import pickle


class PostService:
    @staticmethod
    def get_post_by_id(db: Session, post_id: int) -> Optional[Post]:
        """Get post by ID"""
        return db.query(Post).options(joinedload(Post.author)).filter(Post.id == post_id).first()

    @staticmethod
    def create_post(db: Session, post_create: PostCreate, author_id: int) -> Post:
        db_post = Post(
            title=post_create.title,
            content=post_create.content,
            excerpt=post_create.excerpt,
            featured_image_url=post_create.featured_image_url,
            status=post_create.status,
            author_id=author_id,
            scheduled_publish_time=post_create.scheduled_publish_time,
        )

        if post_create.status == PostStatus.PUBLISHED:
            db_post.published_at = datetime.now(timezone.utc)

        db.add(db_post)
        db.commit()
        db.refresh(db_post)
        return db_post

    @staticmethod
    def update_post(db: Session, post_id: int, post_update: PostUpdate, author_id: int) -> Optional[Post]:
        """Update post"""
        db_post = PostService.get_post_by_id(db, post_id)
        if not db_post or db_post.author_id != author_id:
            return None

        update_data = post_update.dict(exclude_unset=True)
        if "status" in update_data and update_data["status"] == PostStatus.PUBLISHED and db_post.status != PostStatus.PUBLISHED:
            db_post.published_at = datetime.now(timezone.utc)

        for key, value in update_data.items():
            setattr(db_post, key, value)

        db_post.updated_at = datetime.now(timezone.utc)
        db.add(db_post)
        db.commit()
        db.refresh(db_post)

        return db_post

    @staticmethod
    def delete_post(db: Session, post_id: int, author_id: int) -> bool:
        """Delete post"""
        db_post = PostService.get_post_by_id(db, post_id)
        if not db_post or db_post.author_id != author_id:
            return False

        db.delete(db_post)
        db.commit()

        return True

    @staticmethod
    def get_published_posts(db: Session) -> List[Post]:
        posts = db.query(Post).options(joinedload(Post.author)).filter(
            Post.status == PostStatus.PUBLISHED).order_by(Post.created_at.desc()).all()
        return posts

    @staticmethod
    def _enrich_posts_with_comment_counts(db: Session, posts: List[Post]) -> List[Dict[str, Any]]:
        post_ids = [post.id for post in posts]
        if not post_ids:
            return []
        comment_counts = db.query(
            Comment.post_id,
            func.count(Comment.id).label('count')
        ).filter(Comment.post_id.in_(post_ids)).group_by(Comment.post_id).all()

        count_map = {post_id: count for post_id, count in comment_counts}

        enriched = []
        for post in posts:
            post_dict = PostListResponse.model_validate(post).model_dump()
            post_dict['author_full_name'] = post.author.full_name if post.author else None
            post_dict['comments_count'] = count_map.get(post.id, 0)
            enriched.append(post_dict)

        return enriched

    @staticmethod
    def get_user_posts(db: Session, author_id: int) -> List[Post]:
        posts = db.query(Post).options(joinedload(Post.author)).filter(Post.author_id == author_id).order_by(
            Post.created_at.desc()).all()
        return posts

    @staticmethod
    def get_user_published_posts(db: Session, author_id: int) -> List[Post]:
        posts = db.query(Post).options(joinedload(Post.author)).filter(
            and_(Post.author_id == author_id,
                 Post.status == PostStatus.PUBLISHED)
        ).order_by(Post.created_at.desc()).all()
        return posts

    @staticmethod
    def get_user_drafts(db: Session, author_id: int) -> List[Post]:
        posts = db.query(Post).options(joinedload(Post.author)).filter(
            and_(Post.author_id == author_id, Post.status == PostStatus.DRAFT)
        ).order_by(Post.created_at.desc()).all()
        return posts

    @staticmethod
    def get_published_posts_with_details(db: Session):
        posts = db.query(Post).options(joinedload(Post.author)).filter(Post.status == PostStatus.PUBLISHED)\
            .order_by(Post.created_at.desc())\
            .all()

        if not posts:
            return []
        post_ids = [post.id for post in posts]
        comments = db.query(Comment).options(joinedload(Comment.author)).filter(
            Comment.post_id.in_(post_ids)
        ).all()
        comments_by_post = {}
        for comment in comments:
            if comment.post_id not in comments_by_post:
                comments_by_post[comment.post_id] = []
            comments_by_post[comment.post_id].append(comment)

        result = []
        for post in posts:
            author_data = {
                "id": post.author.id,
                "username": post.author.username,
                "full_name": post.author.full_name,
                "profile_image_url": post.author.profile_image_url,
                "bio": post.author.bio,
                "followers_count": post.author.followers_count,
                "following_count": post.author.following_count,
                "created_at": post.author.created_at
            } if post.author else None
            post_comments = comments_by_post.get(post.id, [])
            comments_data = []
            for comment in post_comments:
                comment_author_data = {
                    "id": comment.author.id,
                    "username": comment.author.username,
                    "full_name": comment.author.full_name,
                    "profile_image_url": comment.author.profile_image_url,
                    "bio": comment.author.bio,
                    "followers_count": comment.author.followers_count,
                    "following_count": comment.author.following_count,
                    "created_at": comment.author.created_at
                } if comment.author else None
                comment_data = {
                    "id": comment.id,
                    "content": comment.content,
                    "author_id": comment.author_id,
                    "post_id": comment.post_id,
                    "parent_id": comment.parent_id,
                    "created_at": comment.created_at,
                    "updated_at": comment.updated_at,
                    "author": comment_author_data
                }
                comments_data.append(comment_data)
            post_data = {
                "id": post.id,
                "title": post.title,
                "content": post.content,
                "excerpt": post.excerpt,
                "featured_image_url": post.featured_image_url,
                "status": post.status,
                "author_id": post.author_id,
                "views_count": post.views_count,
                "scheduled_publish_time": post.scheduled_publish_time,
                "created_at": post.created_at,
                "updated_at": post.updated_at,
                "published_at": post.published_at,
                "author": author_data,
                "comments": comments_data,
                "comments_count": len(comments_data)
            }
            result.append(post_data)

        return result

    @staticmethod
    def increment_view_count(db: Session, post_id: int) -> None:
        """Increment post view count"""
        db.query(Post).filter(Post.id == post_id).update(
            {Post.views_count: Post.views_count + 1},
            synchronize_session=False
        )
        db.commit()

    @staticmethod
    def publish_scheduled_posts(db: Session) -> int:
        """Publish scheduled posts that have reached their scheduled time"""
        now = datetime.now(timezone.utc)
        posts = db.query(Post).filter(
            and_(
                Post.status == PostStatus.SCHEDULED,
                Post.scheduled_publish_time <= now
            )
        ).all()

        count = 0
        for post in posts:
            post.status = PostStatus.PUBLISHED
            post.published_at = now
            post.updated_at = now
            db.add(post)
            count += 1

        if count > 0:
            db.commit()
        return count
