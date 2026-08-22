from sqlalchemy.orm import Session
from typing import List, Optional
from app.repositories.destination import DestinationRepository
from app.models.destination import City, Country
from fastapi import HTTPException, status

class DestinationService:
    def __init__(self, db: Session):
        self.repo = DestinationRepository(db)

    def get_country(self, country_id: str) -> Country:
        country = self.repo.get_country_by_id(country_id)
        if not country:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Country not found"
            )
        return country

    def list_countries(self) -> List[Country]:
        return self.repo.list_countries()

    def get_city(self, city_id: str) -> City:
        city = self.repo.get_city_by_id(city_id)
        if not city:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="City not found"
            )
        return city

    def search_cities(self, query: Optional[str] = None, country_id: Optional[str] = None, region: Optional[str] = None) -> List[City]:
        return self.repo.search_cities(query=query, country_id=country_id, region=region)

    def get_popular_cities(self, limit: int = 10) -> List[City]:
        return self.repo.get_popular_cities(limit=limit)
