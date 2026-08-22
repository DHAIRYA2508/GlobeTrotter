from sqlalchemy import Column, String, Text, DateTime, Date, Time, Numeric, Integer, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
from app.core.database import Base

def generate_uuid():
    return str(uuid.uuid4())

class ItineraryDay(Base):
    __tablename__ = "itinerary_days"

    DayId = Column(String(38), primary_key=True, default=generate_uuid)
    StopId = Column(String(38), ForeignKey("trip_stops.StopId", ondelete="CASCADE"), nullable=False)
    DayNumber = Column(Integer, nullable=False)
    Date = Column(Date, nullable=False)
    Title = Column(String(100), nullable=True)
    Notes = Column(Text, nullable=True)
    CreatedOn = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    stop = relationship("TripStop", back_populates="itinerary_days")
    items = relationship("ItineraryItem", back_populates="day", cascade="all, delete-orphan", order_by="ItineraryItem.SequenceOrder")

class ItineraryItem(Base):
    __tablename__ = "itinerary_items"

    ItemId = Column(String(38), primary_key=True, default=generate_uuid)
    DayId = Column(String(38), ForeignKey("itinerary_days.DayId", ondelete="CASCADE"), nullable=False)
    MasterActivityId = Column(String(38), ForeignKey("activities.ActivityId", ondelete="SET NULL"), nullable=True)
    CustomTitle = Column(String(150), nullable=False)
    Notes = Column(Text, nullable=True)
    StartTime = Column(Time, nullable=True)
    EndTime = Column(Time, nullable=True)
    DurationMinutes = Column(Integer, default=60, nullable=False)
    EstimatedCost = Column(Numeric(10, 2), default=0.00, nullable=False)
    ActualCost = Column(Numeric(10, 2), default=0.00, nullable=False)
    Currency = Column(String(3), default="USD", nullable=False)
    SequenceOrder = Column(Integer, default=1, nullable=False)
    Status = Column(String(20), default="Planned", nullable=False)
    CreatedOn = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    day = relationship("ItineraryDay", back_populates="items")
    master_activity = relationship("Activity")
    expenses = relationship("Expense", back_populates="itinerary_item")
