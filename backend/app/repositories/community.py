from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.community import CommunityPost, PostImage, PostLike, PostComment
from app.models.user import User

class CommunityRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_post_by_id(self, post_id: str) -> Optional[CommunityPost]:
        return self.db.query(CommunityPost).filter(CommunityPost.PostId == post_id).first()

    def list_posts(self, limit: int = 10, offset: int = 0) -> List[CommunityPost]:
        return self.db.query(CommunityPost).filter(
            CommunityPost.Status == "Active"
        ).order_by(
            CommunityPost.CreatedOn.desc()
        ).offset(offset).limit(limit).all()

    def create_post(self, post: CommunityPost) -> CommunityPost:
        self.db.add(post)
        self.db.commit()
        self.db.refresh(post)
        return post

    def create_image(self, img: PostImage) -> PostImage:
        self.db.add(img)
        self.db.commit()
        self.db.refresh(img)
        return img

    # Like methods
    def get_like(self, post_id: str, user_id: str) -> Optional[PostLike]:
        return self.db.query(PostLike).filter(
            PostLike.PostId == post_id,
            PostLike.UserId == user_id
        ).first()

    def create_like(self, like: PostLike) -> PostLike:
        self.db.add(like)
        self.db.commit()
        return like

    def delete_like(self, like: PostLike) -> None:
        self.db.delete(like)
        self.db.commit()

    # Comment methods
    def get_comment_by_id(self, comment_id: str) -> Optional[PostComment]:
        return self.db.query(PostComment).filter(PostComment.CommentId == comment_id).first()

    def create_comment(self, comment: PostComment) -> PostComment:
        self.db.add(comment)
        self.db.commit()
        self.db.refresh(comment)
        return comment

    def delete_comment(self, comment: PostComment) -> None:
        self.db.delete(comment)
        self.db.commit()
