from pydantic import BaseModel
from typing import Optional
from decimal import Decimal

class PopularCityAnalytic(BaseModel):
    CityId: str
    CityName: str
    CountryName: str
    IsPopular: int
    TotalTripStops: int
    UniqueTripsVisited: int
    UserBookmarkCount: int

    class Config:
        from_attributes = True

class PopularActivityAnalytic(BaseModel):
    ActivityId: str
    ActivityTitle: str
    CityName: str
    CategoryName: str
    EstimatedCost: Decimal
    Currency: str
    TimesAddedToItineraries: int
    UserBookmarkCount: int

    class Config:
        from_attributes = True

class TripTrendAnalytic(BaseModel):
    CreationMonth: str
    TripStatus: str
    TotalTripsCreated: int
    TotalBudgetSum: Optional[Decimal] = None
    AverageBudgetPerTrip: Optional[Decimal] = None

    class Config:
        from_attributes = True

class UserEngagementAnalytic(BaseModel):
    UserId: str
    Username: str
    Email: str
    TotalTripsCreated: int
    TotalCommunityPosts: int
    TotalPostsLiked: int
    TotalCommentsMade: int

    class Config:
        from_attributes = True
