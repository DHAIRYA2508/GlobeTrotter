from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.schemas.community import CommunityPostCreate, CommunityPostResponse, PostCommentCreate, PostCommentResponse
from app.services.community import CommunityService
from app.api.deps import get_current_user
from app.models.user import User

router = APIRouter()

@router.get("/posts", response_model=List[CommunityPostResponse])
def list_posts(
    limit: int = Query(10, description="Max posts to retrieve"),
    offset: int = Query(0, description="Offset for pagination"),
    db: Session = Depends(get_db)
):
    service = CommunityService(db)
    return service.list_posts(limit=limit, offset=offset)

@router.post("/posts", response_model=CommunityPostResponse, status_code=status.HTTP_201_CREATED)
def create_post(schema: CommunityPostCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = CommunityService(db)
    post = service.create_post(current_user.UserId, schema)
    return service.get_post(post.PostId)

@router.get("/posts/{post_id}", response_model=CommunityPostResponse)
def get_post(post_id: str, db: Session = Depends(get_db)):
    service = CommunityService(db)
    return service.get_post(post_id)

@router.post("/posts/{post_id}/like", status_code=status.HTTP_200_OK)
def like_post(post_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = CommunityService(db)
    service.like_post(post_id, current_user.UserId)
    return {"message": "Post liked successfully"}

@router.delete("/posts/{post_id}/like", status_code=status.HTTP_200_OK)
def unlike_post(post_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = CommunityService(db)
    service.unlike_post(post_id, current_user.UserId)
    return {"message": "Post unliked successfully"}

@router.post("/posts/{post_id}/comments", response_model=PostCommentResponse, status_code=status.HTTP_201_CREATED)
def add_comment(post_id: str, schema: PostCommentCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = CommunityService(db)
    comment = service.add_comment(post_id, current_user.UserId, schema)
    # Return formatted comment with username
    comment_data = comment.__dict__.copy()
    comment_data["Username"] = current_user.Username
    return comment_data

@router.get("/posts/{post_id}/comments", response_model=List[PostCommentResponse])
def list_comments(post_id: str, db: Session = Depends(get_db)):
    service = CommunityService(db)
    return service.list_comments(post_id)
