from sqlalchemy import Column, String, Text, DateTime, Integer, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
from app.core.database import Base

def generate_uuid():
    return str(uuid.uuid4())

class CommunityPost(Base):
    __tablename__ = "community_posts"

    PostId = Column(String(38), primary_key=True, default=generate_uuid)
    UserId = Column(String(38), ForeignKey("users.UserId", ondelete="CASCADE"), nullable=False)
    TripId = Column(String(38), ForeignKey("trips.TripId", ondelete="SET NULL"), nullable=True)
    Title = Column(String(150), nullable=False)
    Content = Column(Text, nullable=False)
    Status = Column(String(20), default="Active", nullable=False)
    CreatedOn = Column(DateTime, default=datetime.utcnow, nullable=False)
    UpdatedOn = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    user = relationship("User")
    trip = relationship("Trip")
    images = relationship("PostImage", back_populates="post", cascade="all, delete-orphan", order_by="PostImage.SortOrder")
    likes = relationship("PostLike", back_populates="post", cascade="all, delete-orphan")
    comments = relationship("PostComment", back_populates="post", cascade="all, delete-orphan", order_by="PostComment.CreatedOn")

class PostImage(Base):
    __tablename__ = "post_images"

    ImageId = Column(String(38), primary_key=True, default=generate_uuid)
    PostId = Column(String(38), ForeignKey("community_posts.PostId", ondelete="CASCADE"), nullable=False)
    ImagePath = Column(String(255), nullable=False)
    SortOrder = Column(Integer, default=1, nullable=False)
    CreatedOn = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    post = relationship("CommunityPost", back_populates="images")

class PostLike(Base):
    __tablename__ = "post_likes"

    PostId = Column(String(38), ForeignKey("community_posts.PostId", ondelete="CASCADE"), primary_key=True)
    UserId = Column(String(38), ForeignKey("users.UserId", ondelete="CASCADE"), primary_key=True)
    LikedOn = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    post = relationship("CommunityPost", back_populates="likes")
    user = relationship("User")

class PostComment(Base):
    __tablename__ = "post_comments"

    CommentId = Column(String(38), primary_key=True, default=generate_uuid)
    PostId = Column(String(38), ForeignKey("community_posts.PostId", ondelete="CASCADE"), nullable=False)
    UserId = Column(String(38), ForeignKey("users.UserId", ondelete="CASCADE"), nullable=False)
    ParentCommentId = Column(String(38), ForeignKey("post_comments.CommentId", ondelete="CASCADE"), nullable=True)
    Content = Column(Text, nullable=False)
    Status = Column(String(20), default="Active", nullable=False)
    CreatedOn = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    post = relationship("CommunityPost", back_populates="comments")
    user = relationship("User")
    parent = relationship("PostComment", remote_side=[CommentId], back_populates="replies")
    replies = relationship("PostComment", back_populates="parent", cascade="all, delete-orphan")
