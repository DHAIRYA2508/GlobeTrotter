from pydantic import BaseModel
from typing import Optional
from decimal import Decimal
from datetime import datetime

class CountryResponse(BaseModel):
    CountryId: str
    CountryCode: str
    CountryName: str
    CurrencyCode: str
    CreatedOn: datetime

    class Config:
        from_attributes = True

class CityBase(BaseModel):
    CityName: str
    CountryId: str
    Region: Optional[str] = None
    Latitude: Optional[Decimal] = None
    Longitude: Optional[Decimal] = None
    Description: Optional[str] = None
    HeroImagePath: Optional[str] = None
    IsPopular: bool = False
    Status: str = "Active"

class CityResponse(CityBase):
    CityId: str
    CreatedOn: datetime
    country: Optional[CountryResponse] = None

    class Config:
        from_attributes = True
