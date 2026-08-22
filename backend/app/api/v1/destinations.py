from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.core.database import get_db
from app.schemas.destination import CityResponse
from app.services.destination import DestinationService

router = APIRouter()

@router.get("", response_model=List[CityResponse])
def search_cities(
    q: Optional[str] = Query(None, description="Search term for city name"),
    country_id: Optional[str] = Query(None, description="Filter by Country ID"),
    region: Optional[str] = Query(None, description="Filter by Region"),
    db: Session = Depends(get_db)
):
    service = DestinationService(db)
    return service.search_cities(query=q, country_id=country_id, region=region)

@router.get("/popular", response_model=List[CityResponse])
def get_popular_cities(
    limit: int = Query(10, description="Max cities to retrieve"),
    db: Session = Depends(get_db)
):
    service = DestinationService(db)
    return service.get_popular_cities(limit=limit)

@router.get("/{city_id}", response_model=CityResponse)
def get_city(city_id: str, db: Session = Depends(get_db)):
    service = DestinationService(db)
    return service.get_city(city_id)
