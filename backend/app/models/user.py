from sqlalchemy import Column, String, Text, DateTime, ForeignKey, Table
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
from app.core.database import Base

def generate_uuid():
    return str(uuid.uuid4())

class Role(Base):
    __tablename__ = "roles"

    RoleId = Column(String(38), primary_key=True, default=generate_uuid)
    RoleName = Column(String(50), unique=True, nullable=False)
    Description = Column(String(255), nullable=True)
    CreatedOn = Column(DateTime, default=datetime.utcnow, nullable=False)

class UserRole(Base):
    __tablename__ = "user_roles"

    UserId = Column(String(38), ForeignKey("users.UserId", ondelete="CASCADE"), primary_key=True)
    RoleId = Column(String(38), ForeignKey("roles.RoleId", ondelete="CASCADE"), primary_key=True)
    AssignedOn = Column(DateTime, default=datetime.utcnow, nullable=False)

class UserProfile(Base):
    __tablename__ = "user_profiles"

    UserId = Column(String(38), ForeignKey("users.UserId", ondelete="CASCADE"), primary_key=True)
    TravelStyle = Column(String(50), nullable=True)
    EmergencyContactName = Column(String(100), nullable=True)
    EmergencyContactPhone = Column(String(30), nullable=True)
    PreferencesJSON = Column(Text, nullable=True)
    UpdatedOn = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

class User(Base):
    __tablename__ = "users"

    UserId = Column(String(38), primary_key=True, default=generate_uuid)
    Username = Column(String(50), unique=True, nullable=False)
    Email = Column(String(100), unique=True, nullable=False)
    PasswordHash = Column(String(255), nullable=False)
    FirstName = Column(String(50), nullable=True)
    LastName = Column(String(50), nullable=True)
    PhoneNumber = Column(String(30), nullable=True)
    City = Column(String(100), nullable=True)
    Country = Column(String(100), nullable=True)
    Bio = Column(Text, nullable=True)
    ProfilePhotoPath = Column(String(255), nullable=True)
    Status = Column(String(20), nullable=False, default="Active")
    CreatedBy = Column(String(38), nullable=True)
    CreatedOn = Column(DateTime, default=datetime.utcnow, nullable=False)
    UpdatedBy = Column(String(38), nullable=True)
    UpdatedOn = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    profile = relationship("UserProfile", uselist=False, backref="user", cascade="all, delete-orphan")
    trips = relationship("Trip", back_populates="owner", cascade="all, delete-orphan")
    roles = relationship("Role", secondary="user_roles", viewonly=True)

    @property
    def Roles(self):
        """List of role names assigned to this user (e.g. ['Admin']), used to expose
        role info to the frontend via UserResponse."""
        return [r.RoleName for r in self.roles]
