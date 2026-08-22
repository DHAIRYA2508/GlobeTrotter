from pydantic import BaseModel, EmailStr, Field, AliasChoices, ConfigDict
from typing import Optional, Dict, Any, List
from datetime import datetime

class UserProfileBase(BaseModel):
    TravelStyle: Optional[str] = None
    EmergencyContactName: Optional[str] = None
    EmergencyContactPhone: Optional[str] = None
    PreferencesJSON: Optional[str] = None

class UserProfileResponse(UserProfileBase):
    UserId: str
    UpdatedOn: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)

class UserRegister(BaseModel):
    Username: str = Field(..., validation_alias=AliasChoices('Username', 'username'), min_length=3, max_length=50)
    Email: EmailStr = Field(..., validation_alias=AliasChoices('Email', 'email'))
    Password: str = Field(..., validation_alias=AliasChoices('Password', 'password'), min_length=6)
    FirstName: Optional[str] = Field(None, validation_alias=AliasChoices('FirstName', 'firstName', 'first_name'))
    LastName: Optional[str] = Field(None, validation_alias=AliasChoices('LastName', 'lastName', 'last_name'))

    model_config = ConfigDict(populate_by_name=True)

class UserLogin(BaseModel):
    Username: str = Field(..., validation_alias=AliasChoices('Username', 'username', 'Email', 'email'))
    Password: str = Field(..., validation_alias=AliasChoices('Password', 'password'))

    model_config = ConfigDict(populate_by_name=True)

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
    Roles: List[str] = []

    class Config:
        from_attributes = True
