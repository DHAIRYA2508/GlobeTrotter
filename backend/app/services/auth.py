from datetime import datetime
from sqlalchemy.orm import Session
from typing import Optional
from app.repositories.user import UserRepository
from app.models.user import User, UserProfile, UserRole
from app.schemas.auth import UserRegister, UserLogin, UserUpdate, UserProfileBase
from app.auth.jwt import get_password_hash, verify_password, create_access_token
from fastapi import HTTPException, status
import uuid

class AuthService:
    def __init__(self, db: Session):
        self.repo = UserRepository(db)

    def register_user(self, schema: UserRegister) -> User:
        # Check duplicate username
        if self.repo.get_by_username(schema.Username):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Username is already taken"
            )
        # Check duplicate email
        if self.repo.get_by_email(schema.Email):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email is already registered"
            )

        # Hash password
        hashed_pwd = get_password_hash(schema.Password)

        # Create user
        new_user = User(
            UserId=str(uuid.uuid4()),
            Username=schema.Username,
            Email=schema.Email,
            PasswordHash=hashed_pwd,
            FirstName=schema.FirstName,
            LastName=schema.LastName,
            Status="Active"
        )
        self.repo.create(new_user)

        # Assign user role
        role = self.repo.get_role_by_name("User")
        if role:
            user_role = UserRole(UserId=new_user.UserId, RoleId=role.RoleId)
            self.repo.assign_role(user_role)

        # Create initial profile
        profile = UserProfile(
            UserId=new_user.UserId,
            TravelStyle="",
            EmergencyContactName="",
            EmergencyContactPhone="",
            PreferencesJSON="{}",
            UpdatedOn=datetime.utcnow()
        )
        self.repo.create_profile(profile)

        return new_user

    def authenticate_user(self, schema: UserLogin) -> dict:
        # Try fetching by username or email
        user = self.repo.get_by_username(schema.Username)
        if not user:
            user = self.repo.get_by_email(schema.Username)

        if not user or not verify_password(schema.Password, user.PasswordHash):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid username or password"
            )

        # Generate JWT
        token_data = {"sub": user.UserId, "username": user.Username}
        token = create_access_token(data=token_data)

        # Check role
        # Quick fallback - role checked from DB or default to 'User'
        role = "User"
        # Join roles check
        # We can just fetch user roles or assume standard user for now. Let's do standard roles from db if available
        return {
            "access_token": token,
            "token_type": "bearer",
            "user": user
        }

    def get_user_by_id(self, user_id: str) -> Optional[User]:
        user = self.repo.get_by_id(user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        return user

    def update_user(self, user_id: str, schema: UserUpdate) -> User:
        user = self.get_user_by_id(user_id)
        for field, value in schema.model_dump(exclude_unset=True).items():
            setattr(user, field, value)
        self.repo.update()
        return user

    def get_profile(self, user_id: str) -> UserProfile:
        profile = self.repo.get_profile(user_id)
        if not profile:
            profile = UserProfile(
                UserId=user_id,
                TravelStyle="",
                EmergencyContactName="",
                EmergencyContactPhone="",
                PreferencesJSON="{}"
            )
            self.repo.create_profile(profile)
        return profile

    def update_profile(self, user_id: str, schema: UserProfileBase) -> UserProfile:
        profile = self.get_profile(user_id)
        for field, value in schema.model_dump(exclude_unset=True).items():
            setattr(profile, field, value)
        self.repo.update()
        return profile
