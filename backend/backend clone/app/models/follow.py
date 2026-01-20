from sqlalchemy import Column, Integer, DateTime, ForeignKey, UniqueConstraint, Index, CheckConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.database import Base


class Follow(Base):
    __tablename__ = "follows"
    id = Column(Integer, primary_key=True, index=True)
    follower_id = Column(Integer, ForeignKey(
        "users.id", ondelete="CASCADE"), nullable=False, index=True)
    followed_id = Column(Integer, ForeignKey(
        "users.id", ondelete="CASCADE"), nullable=False, index=True)
    created_at = Column(DateTime, default=func.now(), nullable=False)
    follower = relationship(
        "User",
        foreign_keys=[follower_id],
        back_populates="following"
    )
    followed = relationship(
        "User",
        foreign_keys=[followed_id],
        back_populates="followers"
    )
    __table_args__ = (
        CheckConstraint('follower_id != followed_id',
                        name='check_not_self_follow'),
        UniqueConstraint('follower_id', 'followed_id',
                         name='uq_follower_followed'),
        Index('idx_follower_id', 'follower_id'),
        Index('idx_followed_id', 'followed_id'),
        Index('idx_follower_followed', 'follower_id', 'followed_id'),
    )

    def __repr__(self):
        return f"<Follow(follower_id={self.follower_id}, followed_id={self.followed_id})>"
