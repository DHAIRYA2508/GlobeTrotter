from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.schemas.trip import (
    TripCreate, TripUpdate, TripResponse, TripStopCreate, TripStopResponse,
    StopAccommodationCreate, StopAccommodationResponse, StopTravelDetailCreate,
    StopTravelDetailResponse, TripStopOrderUpdate
)
from app.services.trip import TripService
from app.api.deps import get_current_user
from app.models.user import User

router = APIRouter()

@router.post("", response_model=TripResponse, status_code=status.HTTP_201_CREATED)
def create_trip(schema: TripCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = TripService(db)
    return service.create_trip(current_user.UserId, schema)

@router.get("", response_model=List[TripResponse])
def list_trips(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = TripService(db)
    return service.list_user_trips(current_user.UserId)

@router.get("/{trip_id}", response_model=TripResponse)
def get_trip(trip_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = TripService(db)
    return service.get_trip(trip_id, current_user.UserId)

@router.put("/{trip_id}", response_model=TripResponse)
def update_trip(trip_id: str, schema: TripUpdate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = TripService(db)
    return service.update_trip(trip_id, current_user.UserId, schema)

@router.delete("/{trip_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_trip(trip_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = TripService(db)
    service.delete_trip(trip_id, current_user.UserId)

# Stops Endpoints
@router.post("/{trip_id}/stops", response_model=TripStopResponse, status_code=status.HTTP_201_CREATED)
def add_stop(trip_id: str, schema: TripStopCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = TripService(db)
    return service.add_stop(trip_id, current_user.UserId, schema)

@router.get("/{trip_id}/stops", response_model=List[TripStopResponse])
def list_stops(trip_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = TripService(db)
    # Checks access internally
    trip = service.get_trip(trip_id, current_user.UserId)
    return trip.stops

@router.put("/{trip_id}/stops/reorder", response_model=List[TripStopResponse])
def reorder_stops(trip_id: str, orders: List[TripStopOrderUpdate], current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = TripService(db)
    return service.reorder_stops(trip_id, current_user.UserId, orders)

@router.put("/{trip_id}/stops/{stop_id}", response_model=TripStopResponse)
def update_stop(trip_id: str, stop_id: str, schema: TripStopCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = TripService(db)
    return service.update_stop(trip_id, stop_id, current_user.UserId, schema)

@router.delete("/{trip_id}/stops/{stop_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_stop(trip_id: str, stop_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = TripService(db)
    service.delete_stop(trip_id, stop_id, current_user.UserId)

# Stop Accommodations Endpoints
@router.post("/{trip_id}/stops/{stop_id}/accommodations", response_model=StopAccommodationResponse, status_code=status.HTTP_201_CREATED)
def add_accommodation(trip_id: str, stop_id: str, schema: StopAccommodationCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = TripService(db)
    return service.add_accommodation(trip_id, stop_id, current_user.UserId, schema)

@router.delete("/{trip_id}/accommodations/{accommodation_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_accommodation(trip_id: str, accommodation_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = TripService(db)
    service.delete_accommodation(trip_id, accommodation_id, current_user.UserId)

# Stop Travel/Transport Details Endpoints
@router.post("/{trip_id}/stops/{stop_id}/travel", response_model=StopTravelDetailResponse, status_code=status.HTTP_201_CREATED)
def add_travel(trip_id: str, stop_id: str, schema: StopTravelDetailCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = TripService(db)
    return service.add_travel(trip_id, stop_id, current_user.UserId, schema)

@router.delete("/{trip_id}/travel/{travel_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_travel(trip_id: str, travel_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = TripService(db)
    service.delete_travel(trip_id, travel_id, current_user.UserId)
