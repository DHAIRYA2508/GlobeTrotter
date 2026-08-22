from sqlalchemy import Column, String, Text, DateTime, Date, Numeric, Integer, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
from app.core.database import Base

def generate_uuid():
    return str(uuid.uuid4())

class Trip(Base):
    __tablename__ = "trips"

    TripId = Column(String(38), primary_key=True, default=generate_uuid)
    OwnerId = Column(String(38), ForeignKey("users.UserId", ondelete="CASCADE"), nullable=False)
    Title = Column(String(150), nullable=False)
    Description = Column(Text, nullable=True)
    StartDate = Column(Date, nullable=False)
    EndDate = Column(Date, nullable=False)
    Budget = Column(Numeric(10, 2), default=0.00, nullable=False)
    Currency = Column(String(3), default="USD", nullable=False)
    CoverImagePath = Column(String(255), nullable=True)
    Visibility = Column(String(20), default="Private", nullable=False)
    ShareToken = Column(String(64), unique=True, nullable=True)
    Status = Column(String(20), default="Draft", nullable=False)
    CreatedBy = Column(String(38), nullable=True)
    CreatedOn = Column(DateTime, default=datetime.utcnow, nullable=False)
    UpdatedBy = Column(String(38), nullable=True)
    UpdatedOn = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    owner = relationship("User", back_populates="trips")
    participants = relationship("TripParticipant", back_populates="trip", cascade="all, delete-orphan")
    stops = relationship("TripStop", back_populates="trip", cascade="all, delete-orphan", order_by="TripStop.SortOrder")
    expenses = relationship("Expense", back_populates="trip", cascade="all, delete-orphan")

class TripParticipant(Base):
    __tablename__ = "trip_participants"

    TripId = Column(String(38), ForeignKey("trips.TripId", ondelete="CASCADE"), primary_key=True)
    UserId = Column(String(38), ForeignKey("users.UserId", ondelete="CASCADE"), primary_key=True)
    Role = Column(String(20), default="Viewer", nullable=False)
    JoinedOn = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    trip = relationship("Trip", back_populates="participants")
    user = relationship("User")

class TripStop(Base):
    __tablename__ = "trip_stops"

    StopId = Column(String(38), primary_key=True, default=generate_uuid)
    TripId = Column(String(38), ForeignKey("trips.TripId", ondelete="CASCADE"), nullable=False)
    CityId = Column(String(38), ForeignKey("cities.CityId", ondelete="RESTRICT"), nullable=False)
    StartDate = Column(Date, nullable=False)
    EndDate = Column(Date, nullable=False)
    SortOrder = Column(Integer, default=1, nullable=False)
    Notes = Column(Text, nullable=True)
    CreatedOn = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    trip = relationship("Trip", back_populates="stops")
    city = relationship("City")
    accommodations = relationship("StopAccommodation", back_populates="stop", cascade="all, delete-orphan")
    itinerary_days = relationship("ItineraryDay", back_populates="stop", cascade="all, delete-orphan", order_by="ItineraryDay.DayNumber")
    expenses = relationship("Expense", back_populates="stop")

class StopAccommodation(Base):
    __tablename__ = "stop_accommodations"

    AccommodationId = Column(String(38), primary_key=True, default=generate_uuid)
    StopId = Column(String(38), ForeignKey("trip_stops.StopId", ondelete="CASCADE"), nullable=False)
    HotelName = Column(String(150), nullable=False)
    Address = Column(String(255), nullable=True)
    CheckInDate = Column(Date, nullable=False)
    CheckOutDate = Column(Date, nullable=False)
    Cost = Column(Numeric(10, 2), default=0.00, nullable=False)
    Currency = Column(String(3), default="USD", nullable=False)
    BookingReference = Column(String(100), nullable=True)
    Notes = Column(Text, nullable=True)
    Status = Column(String(20), default="Confirmed", nullable=False)
    CreatedOn = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    stop = relationship("TripStop", back_populates="accommodations")

class StopTravelDetail(Base):
    __tablename__ = "stop_travel_details"

    TravelId = Column(String(38), primary_key=True, default=generate_uuid)
    DepartureStopId = Column(String(38), ForeignKey("trip_stops.StopId", ondelete="CASCADE"), nullable=False)
    ArrivalStopId = Column(String(38), ForeignKey("trip_stops.StopId", ondelete="CASCADE"), nullable=False)
    TransportType = Column(String(30), default="Flight", nullable=False)
    DepartureTime = Column(DateTime, nullable=False)
    ArrivalTime = Column(DateTime, nullable=False)
    Carrier = Column(String(100), nullable=True)
    BookingReference = Column(String(100), nullable=True)
    Cost = Column(Numeric(10, 2), default=0.00, nullable=False)
    Currency = Column(String(3), default="USD", nullable=False)
    Notes = Column(Text, nullable=True)
    CreatedOn = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    departure_stop = relationship("TripStop", foreign_keys=[DepartureStopId])
    arrival_stop = relationship("TripStop", foreign_keys=[ArrivalStopId])
