from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.services.itinerary import ItineraryService
from app.services.trip import TripService
from app.api.deps import get_current_user
from app.models.user import User

router = APIRouter()

@router.get("/trips/{trip_id}")
def get_trip_calendar(trip_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    itinerary_service = ItineraryService(db)
    trip_service = TripService(db)
    
    # Verify access
    trip_service.get_trip(trip_id, current_user.UserId)
    
    # Retrieve days and format them
    days = itinerary_service.get_trip_itinerary(trip_id, current_user.UserId)
    
    calendar_data = []
    for d in days:
        stop = d.stop
        city_name = stop.city.CityName if stop and stop.city else "Unknown City"
        
        activities = []
        for item in d.items:
            activities.append({
                "ItemId": item.ItemId,
                "Title": item.CustomTitle,
                "StartTime": item.StartTime.isoformat() if item.StartTime else None,
                "Duration": item.DurationMinutes,
                "Cost": float(item.ActualCost) if item.ActualCost else float(item.EstimatedCost)
            })
            
        calendar_data.append({
            "Date": d.Date.isoformat(),
            "City": city_name,
            "Day": d.DayNumber,
            "Activities": activities
        })
        
    return calendar_data
