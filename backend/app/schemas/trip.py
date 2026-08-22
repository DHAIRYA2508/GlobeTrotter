from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List
from decimal import Decimal
from datetime import datetime, date
from app.schemas.destination import CityResponse
from app.schemas.auth import UserResponse

class StopAccommodationCreate(BaseModel):
    HotelName: str = Field(..., max_length=150)
    Address: Optional[str] = None
    CheckInDate: date
    CheckOutDate: date
    Cost: Decimal = Field(default=0.00)
    Currency: str = Field(default="USD", max_length=3)
    BookingReference: Optional[str] = None
    Notes: Optional[str] = None
    Status: str = "Confirmed"

class StopAccommodationResponse(StopAccommodationCreate):
    AccommodationId: str
    StopId: str
    CreatedOn: datetime

    class Config:
        from_attributes = True

class StopTravelDetailCreate(BaseModel):
    ArrivalStopId: str
    TransportType: str = Field(default="Flight")
    DepartureTime: datetime
    ArrivalTime: datetime
    Carrier: Optional[str] = None
    BookingReference: Optional[str] = None
    Cost: Decimal = Field(default=0.00)
    Currency: str = Field(default="USD", max_length=3)
    Notes: Optional[str] = None

class StopTravelDetailResponse(StopTravelDetailCreate):
    TravelId: str
    DepartureStopId: str
    CreatedOn: datetime

    class Config:
        from_attributes = True

class TripStopCreate(BaseModel):
    CityId: str
    StartDate: date
    EndDate: date
    SortOrder: int = 1
    Notes: Optional[str] = None

class TripStopResponse(BaseModel):
    StopId: str
    TripId: str
    CityId: str
    StartDate: date
    EndDate: date
    SortOrder: int
    Notes: Optional[str] = None
    CreatedOn: datetime
    city: Optional[CityResponse] = None
    accommodations: List[StopAccommodationResponse] = []

    model_config = ConfigDict(from_attributes=True)

class TripCreate(BaseModel):
    Title: str = Field(..., max_length=150)
    Description: Optional[str] = None
    StartDate: date
    EndDate: date
    Budget: Decimal = Field(default=0.00)
    Currency: str = Field(default="USD", max_length=3)
    CoverImagePath: Optional[str] = None
    Visibility: str = "Private"
    Status: str = "Draft"

class TripUpdate(BaseModel):
    Title: Optional[str] = None
    Description: Optional[str] = None
    StartDate: Optional[date] = None
    EndDate: Optional[date] = None
    Budget: Optional[Decimal] = None
    Currency: Optional[str] = None
    CoverImagePath: Optional[str] = None
    Visibility: Optional[str] = None
    Status: Optional[str] = None

class TripStopOrderUpdate(BaseModel):
    StopId: str
    SortOrder: int

class TripResponse(BaseModel):
    TripId: str
    OwnerId: str
    Title: str
    Description: Optional[str] = None
    StartDate: date
    EndDate: date
    Budget: Decimal
    Currency: str
    CoverImagePath: Optional[str] = None
    Visibility: str
    ShareToken: Optional[str] = None
    Status: str
    CreatedOn: datetime
    UpdatedOn: datetime
    stops: List[TripStopResponse] = []

    class Config:
        from_attributes = True
