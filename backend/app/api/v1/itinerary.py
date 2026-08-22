from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.schemas.itinerary import ItineraryDayCreate, ItineraryDayResponse, ItineraryItemCreate, ItineraryItemResponse, ItineraryItemUpdate
from app.services.itinerary import ItineraryService
from app.api.deps import get_current_user
from app.models.user import User

router = APIRouter()

@router.get("/trips/{trip_id}", response_model=List[ItineraryDayResponse])
def get_trip_itinerary(trip_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = ItineraryService(db)
    return service.get_trip_itinerary(trip_id, current_user.UserId)

@router.post("/stops/{stop_id}/days", response_model=ItineraryDayResponse, status_code=status.HTTP_201_CREATED)
def create_day(stop_id: str, trip_id: str, schema: ItineraryDayCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = ItineraryService(db)
    return service.create_day(stop_id, trip_id, current_user.UserId, schema)

@router.get("/stops/{stop_id}/days", response_model=List[ItineraryDayResponse])
def list_days(stop_id: str, trip_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = ItineraryService(db)
    return service.get_days_by_stop(stop_id, trip_id, current_user.UserId)

@router.post("/days/{day_id}/items", response_model=ItineraryItemResponse, status_code=status.HTTP_201_CREATED)
def create_item(day_id: str, trip_id: str, schema: ItineraryItemCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = ItineraryService(db)
    return service.create_item(day_id, trip_id, current_user.UserId, schema)

@router.put("/items/{item_id}", response_model=ItineraryItemResponse)
def update_item(item_id: str, trip_id: str, schema: ItineraryItemUpdate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = ItineraryService(db)
    return service.update_item(item_id, trip_id, current_user.UserId, schema)

@router.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: str, trip_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = ItineraryService(db)
    service.delete_item(item_id, trip_id, current_user.UserId)
