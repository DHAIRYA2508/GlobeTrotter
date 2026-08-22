from sqlalchemy import Column, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class UserSavedCity(Base):
    __tablename__ = "user_saved_cities"

    UserId = Column(String(38), ForeignKey("users.UserId", ondelete="CASCADE"), primary_key=True)
    CityId = Column(String(38), ForeignKey("cities.CityId", ondelete="CASCADE"), primary_key=True)
    SavedOn = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    user = relationship("User")
    city = relationship("City")

class UserSavedActivity(Base):
    __tablename__ = "user_saved_activities"

    UserId = Column(String(38), ForeignKey("users.UserId", ondelete="CASCADE"), primary_key=True)
    ActivityId = Column(String(38), ForeignKey("activities.ActivityId", ondelete="CASCADE"), primary_key=True)
    SavedOn = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    user = relationship("User")
    activity = relationship("Activity")

class UserSavedTrip(Base):
    __tablename__ = "user_saved_trips"

    UserId = Column(String(38), ForeignKey("users.UserId", ondelete="CASCADE"), primary_key=True)
    TripId = Column(String(38), ForeignKey("trips.TripId", ondelete="CASCADE"), primary_key=True)
    SavedOn = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    user = relationship("User")
    trip = relationship("Trip")
