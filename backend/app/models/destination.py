from sqlalchemy import Column, String, Text, DateTime, Decimal, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
from app.core.database import Base

def generate_uuid():
    return str(uuid.uuid4())

class Country(Base):
    __tablename__ = "countries"

    CountryId = Column(String(38), primary_key=True, default=generate_uuid)
    CountryCode = Column(String(3), unique=True, nullable=False)
    CountryName = Column(String(100), unique=True, nullable=False)
    CurrencyCode = Column(String(3), nullable=False, default="USD")
    CreatedOn = Column(DateTime, default=datetime.utcnow, nullable=False)

    cities = relationship("City", back_populates="country")

class City(Base):
    __tablename__ = "cities"

    CityId = Column(String(38), primary_key=True, default=generate_uuid)
    CountryId = Column(String(38), ForeignKey("countries.CountryId", ondelete="RESTRICT"), nullable=False)
    CityName = Column(String(100), nullable=False)
    Region = Column(String(100), nullable=True)
    Latitude = Column(Decimal(10, 8), nullable=True)
    Longitude = Column(Decimal(11, 8), nullable=True)
    Description = Column(Text, nullable=True)
    HeroImagePath = Column(String(255), nullable=True)
    IsPopular = Column(Boolean, default=False, nullable=False)
    Status = Column(String(20), nullable=False, default="Active")
    CreatedOn = Column(DateTime, default=datetime.utcnow, nullable=False)

    country = relationship("Country", back_populates="cities")
    activities = relationship("Activity", back_populates="city")

class ActivityCategory(Base):
    __tablename__ = "activity_categories"

    CategoryId = Column(String(38), primary_key=True, default=generate_uuid)
    CategoryName = Column(String(50), unique=True, nullable=False)
    Description = Column(String(255), nullable=True)
    CreatedOn = Column(DateTime, default=datetime.utcnow, nullable=False)

    activities = relationship("Activity", back_populates="category")

class Activity(Base):
    __tablename__ = "activities"

    ActivityId = Column(String(38), primary_key=True, default=generate_uuid)
    CityId = Column(String(38), ForeignKey("cities.CityId", ondelete="RESTRICT"), nullable=False)
    CategoryId = Column(String(38), ForeignKey("activity_categories.CategoryId", ondelete="RESTRICT"), nullable=False)
    Title = Column(String(150), nullable=False)
    Description = Column(Text, nullable=True)
    EstimatedCost = Column(Decimal(10, 2), default=0.00, nullable=False)
    Currency = Column(String(3), default="USD", nullable=False)
    DurationMinutes = Column(Decimal(10, 0), default=60, nullable=False)
    ImagePath = Column(String(255), nullable=True)
    Status = Column(String(20), nullable=False, default="Active")
    CreatedOn = Column(DateTime, default=datetime.utcnow, nullable=False)

    city = relationship("City", back_populates="activities")
    category = relationship("ActivityCategory", back_populates="activities")
