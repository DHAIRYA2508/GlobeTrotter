from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.core.database import get_db
from app.schemas.activity import ActivityResponse
from app.services.activity import ActivityService

router = APIRouter()

@router.get("", response_model=List[ActivityResponse])
def search_activities(
    city_id: Optional[str] = Query(None, description="Filter by City ID"),
    category_id: Optional[str] = Query(None, description="Filter by Category ID"),
    q: Optional[str] = Query(None, description="Text search term"),
    db: Session = Depends(get_db)
):
    service = ActivityService(db)
    return service.search_activities(city_id=city_id, category_id=category_id, query=q)

@router.get("/{activity_id}", response_model=ActivityResponse)
def get_activity(activity_id: str, db: Session = Depends(get_db)):
    service = ActivityService(db)
    return service.get_activity(activity_id)
