from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import List
from app.schemas.admin import PopularCityAnalytic, PopularActivityAnalytic, TripTrendAnalytic, UserEngagementAnalytic

class AdminService:
    def __init__(self, db: Session):
        self.db = db

    def get_popular_cities(self) -> List[PopularCityAnalytic]:
        sql = text("SELECT * FROM vw_admin_popular_cities ORDER BY TotalTripStops DESC, UniqueTripsVisited DESC")
        results = self.db.execute(sql).fetchall()
        return [PopularCityAnalytic.model_validate(r._asdict()) for r in results]

    def get_popular_activities(self) -> List[PopularActivityAnalytic]:
        sql = text("SELECT * FROM vw_admin_popular_activities ORDER BY TimesAddedToItineraries DESC")
        results = self.db.execute(sql).fetchall()
        return [PopularActivityAnalytic.model_validate(r._asdict()) for r in results]

    def get_trip_trends(self) -> List[TripTrendAnalytic]:
        sql = text("SELECT * FROM vw_admin_trip_trends ORDER BY CreationMonth DESC")
        results = self.db.execute(sql).fetchall()
        return [TripTrendAnalytic.model_validate(r._asdict()) for r in results]

    def get_user_engagement(self) -> List[UserEngagementAnalytic]:
        sql = text("SELECT * FROM vw_admin_user_engagement ORDER BY TotalTripsCreated DESC")
        results = self.db.execute(sql).fetchall()
        return [UserEngagementAnalytic.model_validate(r._asdict()) for r in results]
