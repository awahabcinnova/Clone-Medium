
# Database Models - SQLAlchemy ORM Models

<div align="center">

[![SQLAlchemy](https://img.shields.io/badge/sqlalchemy-%5E2.0-blue.svg)](https://www.sqlalchemy.org/)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![PostgreSQL](https://img.shields.io/badge/postgresql-%5E13.0-blue.svg)](https://www.postgresql.org/)

</div>

> SQLAlchemy ORM models defining the database schema for the Medium clone application with relationships and validations.

## 📁 Directory Structure

```
models/
├── __init__.py            # Model imports and Base definition
├── user.py                # User model with authentication fields
├── post.py                # Post model with content and metadata
├── comment.py             # Comment model with threading support
├── follow.py              # Follow relationship model
└── ...                    # Additional models as needed
```

## 🚀 Model Categories

### User Models
- **User**: Core user model with authentication fields
- **UserProfile**: Extended user profile information

### Content Models
- **Post**: Article/blog post model
- **Comment**: Comment model supporting threaded discussions
- **Tag**: Content tagging system

### Relationship Models
- **Follow**: User following relationships
- **Like**: Content liking relationships
- **Bookmark**: Saved content relationships

## 🏗️ Model Architecture

### Base Model Pattern
```python
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import DateTime
from datetime import datetime

class Base(DeclarativeBase):
    """Base class for all models"""
    pass

class TimestampMixin:
    """Mixin class to add timestamp fields to models"""
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, 
        default=datetime.utcnow, 
        onupdate=datetime.utcnow
    )
```

### User Model Example
```python
from sqlalchemy import String, Boolean, Integer, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List
from app.models.base import Base, TimestampMixin

class User(Base, TimestampMixin):
    __tablename__ = "users"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String, unique=True, index=True, nullable=False)
    username: Mapped[str] = mapped_column(String, unique=True, index=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    is_verified: Mapped[bool] = mapped_column(Boolean, default=False)
    bio: Mapped[str] = mapped_column(Text, nullable=True)
    avatar_url: Mapped[str] = mapped_column(String, nullable=True)
    
    # Relationships
    posts: Mapped[List["Post"]] = relationship("Post", back_populates="author", cascade="all, delete-orphan")
    comments: Mapped[List["Comment"]] = relationship("Comment", back_populates="author", cascade="all, delete-orphan")
    followers: Mapped[List["Follow"]] = relationship("Follow", foreign_keys="[Follow.followed_id]", back_populates="followed", cascade="all, delete-orphan")
    following: Mapped[List["Follow"]] = relationship("Follow", foreign_keys="[Follow.follower_id]", back_populates="follower", cascade="all, delete-orphan")
```

### Post Model Example
```python
from sqlalchemy import String, Text, Integer, ForeignKey, DateTime, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List
from app.models.base import Base, TimestampMixin

class Post(Base, TimestampMixin):
    __tablename__ = "posts"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String, nullable=False)
    slug: Mapped[str] = mapped_column(String, unique=True, index=True, nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    excerpt: Mapped[str] = mapped_column(Text, nullable=True)
    is_published: Mapped[bool] = mapped_column(Boolean, default=False)
    published_at: Mapped[DateTime] = mapped_column(DateTime, nullable=True)
    author_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Relationships
    author: Mapped["User"] = relationship("User", back_populates="posts")
    comments: Mapped[List["Comment"]] = relationship("Comment", back_populates="post", cascade="all, delete-orphan")
    tags: Mapped[List["PostTag"]] = relationship("PostTag", back_populates="post", cascade="all, delete-orphan")
```

## 🔐 Security Features

### Password Hashing
```python
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class User(Base, TimestampMixin):
    # ... other fields ...
    
    def verify_password(self, plain_password: str) -> bool:
        """Verify the provided password against the stored hash"""
        return pwd_context.verify(plain_password, self.hashed_password)
    
    @staticmethod
    def get_password_hash(password: str) -> str:
        """Generate password hash from plain text password"""
        return pwd_context.hash(password)
```

### Field Validation
- **Email Validation**: Ensuring proper email format
- **Unique Constraints**: Preventing duplicate entries
- **Length Limits**: Protecting against oversized inputs
- **Indexing**: Optimizing query performance

## 🚀 Performance Optimizations

### Indexing Strategy
```python
from sqlalchemy import Index

class Post(Base, TimestampMixin):
    __tablename__ = "posts"
    
    # Primary key with index
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    
    # Frequently queried fields with indexes
    title: Mapped[str] = mapped_column(String, nullable=False)
    slug: Mapped[str] = mapped_column(String, unique=True, index=True, nullable=False)
    author_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), index=True)
    
    # Composite index for common queries
    __table_args__ = (
        Index('idx_posts_author_published', 'author_id', 'is_published'),
        Index('idx_posts_created_at', 'created_at'),
    )
```

### Relationship Loading
```python
from sqlalchemy.orm import selectinload

# Efficient loading of related data
def get_post_with_author_and_comments(db: Session, post_id: int):
    return db.query(Post).options(
        selectinload(Post.author),
        selectinload(Post.comments).selectinload(Comment.author)
    ).filter(Post.id == post_id).first()
```

## 🧪 Testing Strategies

### Model Testing
```python
import pytest
from sqlalchemy.exc import IntegrityError
from app.models import User, Post
from app.database import get_db_session

def test_user_creation():
    """Test successful user creation"""
    user = User(
        email="test@example.com",
        username="testuser",
        hashed_password="hashed_password"
    )
    
    assert user.email == "test@example.com"
    assert user.username == "testuser"
    assert user.is_active == True

def test_unique_email_constraint():
    """Test that email must be unique"""
    user1 = User(email="duplicate@example.com", username="user1", hashed_password="hash")
    user2 = User(email="duplicate@example.com", username="user2", hashed_password="hash")
    
    # This should raise an IntegrityError when committed to DB
    with pytest.raises(IntegrityError):
        db.session.add(user1)
        db.session.add(user2)
        db.session.commit()

def test_post_relationships():
    """Test post relationships with author"""
    user = User(email="author@example.com", username="author", hashed_password="hash")
    post = Post(title="Test Post", content="Content", author=user)
    
    assert post.author == user
    assert post in user.posts
```

## 🚢 Migration Compatibility

### Alembic Integration
```python
# Example of how models work with Alembic migrations
from alembic import op
import sqlalchemy as sa

# Migration script example
def upgrade():
    op.create_table(
        'users',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('email', sa.String(), nullable=False),
        sa.Column('username', sa.String(), nullable=False),
        sa.Column('hashed_password', sa.String(), nullable=False),
        sa.Column('is_active', sa.Boolean(), nullable=False, default=True),
        sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.text('now()')),
        sa.Column('updated_at', sa.DateTime(), nullable=False, server_default=sa.text('now()')),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('email'),
        sa.UniqueConstraint('username')
    )
```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](../../LICENSE) file for details.

---

<div align="center">

Part of the Medium Clone FastAPI Backend Application

</div>