from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class PostImageResponse(BaseModel):
    ImageId: str
    PostId: str
    ImagePath: str
    SortOrder: int
    CreatedOn: datetime

    class Config:
        from_attributes = True

class PostLikeResponse(BaseModel):
    PostId: str
    UserId: str
    LikedOn: datetime

    class Config:
        from_attributes = True

class PostCommentCreate(BaseModel):
    Content: str
    ParentCommentId: Optional[str] = None

class PostCommentResponse(BaseModel):
    CommentId: str
    PostId: str
    UserId: str
    ParentCommentId: Optional[str] = None
    Content: str
    Status: str
    CreatedOn: datetime
    Username: Optional[str] = None

    class Config:
        from_attributes = True

class CommunityPostCreate(BaseModel):
    Title: str = Field(..., max_length=150)
    Content: str
    TripId: Optional[str] = None
    ImagePaths: List[str] = []

class CommunityPostResponse(BaseModel):
    PostId: str
    UserId: str
    TripId: Optional[str] = None
    Title: str
    Content: str
    Status: str
    CreatedOn: datetime
    UpdatedOn: datetime
    Username: Optional[str] = None
    images: List[PostImageResponse] = []
    likes_count: int = 0
    comments_count: int = 0

    class Config:
        from_attributes = True
