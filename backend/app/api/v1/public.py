from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.trip import TripResponse
from app.services.trip import TripService

router = APIRouter()

@router.get("/trips/{trip_id}", response_model=TripResponse)
def get_public_trip(trip_id: str, db: Session = Depends(get_db)):
    service = TripService(db)
    return service.get_public_trip(trip_id)
