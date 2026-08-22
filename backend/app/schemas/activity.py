from pydantic import BaseModel
from typing import Optional
from decimal import Decimal
from datetime import datetime

class ActivityCategoryResponse(BaseModel):
    CategoryId: str
    CategoryName: str
    Description: Optional[str] = None
    CreatedOn: datetime

    class Config:
        from_attributes = True

class ActivityResponse(BaseModel):
    ActivityId: str
    CityId: str
    CategoryId: str
    Title: str
    Description: Optional[str] = None
    EstimatedCost: Decimal
    Currency: str
    DurationMinutes: Decimal
    ImagePath: Optional[str] = None
    Status: str
    CreatedOn: datetime
    category: Optional[ActivityCategoryResponse] = None

    class Config:
        from_attributes = True
