from pydantic import BaseModel, EmailStr, Field
from typing import Optional, Dict, Any
from datetime import datetime

class UserProfileBase(BaseModel):
    TravelStyle: Optional[str] = None
    EmergencyContactName: Optional[str] = None
    EmergencyContactPhone: Optional[str] = None
    PreferencesJSON: Optional[str] = None

class UserProfileResponse(UserProfileBase):
    UserId: str
    UpdatedOn: datetime

    class Config:
        from_attributes = True

class UserRegister(BaseModel):
    Username: str = Field(..., min_length=3, max_length=50)
    Email: EmailStr
    Password: str = Field(..., min_length=6)
    FirstName: Optional[str] = None
    LastName: Optional[str] = None

class UserLogin(BaseModel):
    Username: str
    Password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    UserId: Optional[str] = None
    Username: Optional[str] = None

class UserUpdate(BaseModel):
    FirstName: Optional[str] = None
    LastName: Optional[str] = None
    PhoneNumber: Optional[str] = None
    City: Optional[str] = None
    Country: Optional[str] = None
    Bio: Optional[str] = None
    ProfilePhotoPath: Optional[str] = None

class UserResponse(BaseModel):
    UserId: str
    Username: str
    Email: EmailStr
    FirstName: Optional[str] = None
    LastName: Optional[str] = None
    PhoneNumber: Optional[str] = None
    City: Optional[str] = None
    Country: Optional[str] = None
    Bio: Optional[str] = None
    ProfilePhotoPath: Optional[str] = None
    Status: str
    CreatedOn: datetime
    profile: Optional[UserProfileResponse] = None

    class Config:
        from_attributes = True
