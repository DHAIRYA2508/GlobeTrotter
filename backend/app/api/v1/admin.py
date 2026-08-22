from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.schemas.admin import PopularCityAnalytic, PopularActivityAnalytic, TripTrendAnalytic, UserEngagementAnalytic
from app.services.admin import AdminService
from app.api.deps import get_current_admin
from app.models.user import User

router = APIRouter()

@router.get("/popular/cities", response_model=List[PopularCityAnalytic])
def get_popular_cities(current_admin: User = Depends(get_current_admin), db: Session = Depends(get_db)):
    service = AdminService(db)
    return service.get_popular_cities()

@router.get("/popular/activities", response_model=List[PopularActivityAnalytic])
def get_popular_activities(current_admin: User = Depends(get_current_admin), db: Session = Depends(get_db)):
    service = AdminService(db)
    return service.get_popular_activities()

@router.get("/trends/trips", response_model=List[TripTrendAnalytic])
def get_trip_trends(current_admin: User = Depends(get_current_admin), db: Session = Depends(get_db)):
    service = AdminService(db)
    return service.get_trip_trends()

@router.get("/trends/user-engagement", response_model=List[UserEngagementAnalytic])
def get_user_engagement(current_admin: User = Depends(get_current_admin), db: Session = Depends(get_db)):
    service = AdminService(db)
    return service.get_user_engagement()
