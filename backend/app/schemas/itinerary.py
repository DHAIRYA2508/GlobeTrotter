from pydantic import BaseModel, Field
from typing import Optional, List
from decimal import Decimal
from datetime import datetime, date, time
from app.schemas.activity import ActivityResponse

class ItineraryItemCreate(BaseModel):
    MasterActivityId: Optional[str] = None
    CustomTitle: str = Field(..., max_length=150)
    Notes: Optional[str] = None
    StartTime: Optional[time] = None
    EndTime: Optional[time] = None
    DurationMinutes: int = 60
    EstimatedCost: Decimal = Field(default=0.00)
    ActualCost: Decimal = Field(default=0.00)
    Currency: str = "USD"
    SequenceOrder: int = 1
    Status: str = "Planned"

class ItineraryItemUpdate(BaseModel):
    CustomTitle: Optional[str] = None
    Notes: Optional[str] = None
    StartTime: Optional[time] = None
    EndTime: Optional[time] = None
    DurationMinutes: Optional[int] = None
    EstimatedCost: Optional[Decimal] = None
    ActualCost: Optional[Decimal] = None
    Currency: Optional[str] = None
    SequenceOrder: Optional[int] = None
    Status: Optional[str] = None

class ItineraryItemResponse(BaseModel):
    ItemId: str
    DayId: str
    MasterActivityId: Optional[str] = None
    CustomTitle: str
    Notes: Optional[str] = None
    StartTime: Optional[time] = None
    EndTime: Optional[time] = None
    DurationMinutes: int
    EstimatedCost: Decimal
    ActualCost: Decimal
    Currency: str
    SequenceOrder: int
    Status: str
    CreatedOn: datetime
    master_activity: Optional[ActivityResponse] = None

    class Config:
        from_attributes = True

class ItineraryDayCreate(BaseModel):
    DayNumber: int
    Date: date
    Title: Optional[str] = None
    Notes: Optional[str] = None

class ItineraryDayResponse(BaseModel):
    DayId: str
    StopId: str
    DayNumber: int
    Date: date
    Title: Optional[str] = None
    Notes: Optional[str] = None
    CreatedOn: datetime
    items: List[ItineraryItemResponse] = []

    class Config:
        from_attributes = True
