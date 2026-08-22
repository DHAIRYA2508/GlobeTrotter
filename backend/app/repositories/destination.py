from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.destination import City, Country

class DestinationRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_country_by_id(self, country_id: str) -> Optional[Country]:
        return self.db.query(Country).filter(Country.CountryId == country_id).first()

    def get_city_by_id(self, city_id: str) -> Optional[City]:
        return self.db.query(City).filter(City.CityId == city_id).first()

    def list_countries(self) -> List[Country]:
        return self.db.query(Country).order_by(Country.CountryName).all()

    def search_cities(self, query: Optional[str] = None, country_id: Optional[str] = None, region: Optional[str] = None, active_only: bool = True) -> List[City]:
        q = self.db.query(City)
        if active_only:
            q = q.filter(City.Status == "Active")
        if query:
            q = q.filter(City.CityName.ilike(f"%{query}%"))
        if country_id:
            q = q.filter(City.CountryId == country_id)
        if region:
            q = q.filter(City.Region.ilike(f"%{region}%"))
        return q.order_by(City.CityName).all()

    def get_popular_cities(self, limit: int = 10) -> List[City]:
        return self.db.query(City).filter(City.IsPopular == 1, City.Status == "Active").limit(limit).all()
