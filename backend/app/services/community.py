from sqlalchemy.orm import Session
from typing import List, Optional
from app.repositories.community import CommunityRepository
from app.repositories.user import UserRepository
from app.models.community import CommunityPost, PostImage, PostLike, PostComment
from app.schemas.community import CommunityPostCreate, PostCommentCreate
from fastapi import HTTPException, status
import uuid

class CommunityService:
    def __init__(self, db: Session):
        self.repo = CommunityRepository(db)
        self.user_repo = UserRepository(db)

    def list_posts(self, limit: int = 10, offset: int = 0) -> List[dict]:
        posts = self.repo.list_posts(limit=limit, offset=offset)
        results = []
        for post in posts:
            user = self.user_repo.get_by_id(post.UserId)
            username = user.Username if user else "Anonymous"
            results.append({
                "PostId": post.PostId,
                "UserId": post.UserId,
                "TripId": post.TripId,
                "Title": post.Title,
                "Content": post.Content,
                "Status": post.Status,
                "CreatedOn": post.CreatedOn,
                "UpdatedOn": post.UpdatedOn,
                "Username": username,
                "images": post.images,
                "likes_count": len(post.likes),
                "comments_count": len(post.comments)
            })
        return results

    def get_post(self, post_id: str) -> dict:
        post = self.repo.get_post_by_id(post_id)
        if not post or post.Status != "Active":
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
        
        user = self.user_repo.get_by_id(post.UserId)
        username = user.Username if user else "Anonymous"
        
        return {
            "PostId": post.PostId,
            "UserId": post.UserId,
            "TripId": post.TripId,
            "Title": post.Title,
            "Content": post.Content,
            "Status": post.Status,
            "CreatedOn": post.CreatedOn,
            "UpdatedOn": post.UpdatedOn,
            "Username": username,
            "images": post.images,
            "likes_count": len(post.likes),
            "comments_count": len(post.comments)
        }

    def create_post(self, user_id: str, schema: CommunityPostCreate) -> CommunityPost:
        new_post = CommunityPost(
            PostId=str(uuid.uuid4()),
            UserId=user_id,
            TripId=schema.TripId,
            Title=schema.Title,
            Content=schema.Content,
            Status="Active"
        )
        self.repo.create_post(new_post)

        for idx, path in enumerate(schema.ImagePaths):
            new_img = PostImage(
                ImageId=str(uuid.uuid4()),
                PostId=new_post.PostId,
                ImagePath=path,
                SortOrder=idx + 1
            )
            self.repo.create_image(new_img)

        return new_post

    def like_post(self, post_id: str, user_id: str) -> PostLike:
        # Check if already liked
        existing = self.repo.get_like(post_id, user_id)
        if existing:
            return existing

        new_like = PostLike(
            PostId=post_id,
            UserId=user_id
        )
        return self.repo.create_like(new_like)

    def unlike_post(self, post_id: str, user_id: str) -> None:
        like = self.repo.get_like(post_id, user_id)
        if not like:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Like not found")
        self.repo.delete_like(like)

    def add_comment(self, post_id: str, user_id: str, schema: PostCommentCreate) -> PostComment:
        post = self.repo.get_post_by_id(post_id)
        if not post:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")

        # Verify parent comment if nested
        if schema.ParentCommentId:
            parent = self.repo.get_comment_by_id(schema.ParentCommentId)
            if not parent or parent.PostId != post_id:
                raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid parent comment")

        new_comment = PostComment(
            CommentId=str(uuid.uuid4()),
            PostId=post_id,
            UserId=user_id,
            ParentCommentId=schema.ParentCommentId,
            Content=schema.Content,
            Status="Active"
        )
        return self.repo.create_comment(new_comment)

    def list_comments(self, post_id: str) -> List[dict]:
        post = self.repo.get_post_by_id(post_id)
        if not post:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
        
        results = []
        for comment in post.comments:
            user = self.user_repo.get_by_id(comment.UserId)
            username = user.Username if user else "Anonymous"
            results.append({
                "CommentId": comment.CommentId,
                "PostId": comment.PostId,
                "UserId": comment.UserId,
                "ParentCommentId": comment.ParentCommentId,
                "Content": comment.Content,
                "Status": comment.Status,
                "CreatedOn": comment.CreatedOn,
                "Username": username
            })
        return results

    def delete_comment(self, comment_id: str, user_id: str) -> None:
        comment = self.repo.get_comment_by_id(comment_id)
        if not comment:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Comment not found")
        if comment.UserId != user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only the author can delete this comment")
        self.repo.delete_comment(comment)
