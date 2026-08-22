from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.auth import UserResponse, UserUpdate, UserProfileResponse, UserProfileBase
from app.services.auth import AuthService
from app.api.deps import get_current_user
from app.models.user import User

router = APIRouter()

@router.get("/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user

@router.put("/me", response_model=UserResponse)
def update_me(schema: UserUpdate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = AuthService(db)
    return service.update_user(current_user.UserId, schema)

@router.get("/me/profile", response_model=UserProfileResponse)
def get_me_profile(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = AuthService(db)
    return service.get_profile(current_user.UserId)

@router.put("/me/profile", response_model=UserProfileResponse)
def update_me_profile(schema: UserProfileBase, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = AuthService(db)
    return service.update_profile(current_user.UserId, schema)
