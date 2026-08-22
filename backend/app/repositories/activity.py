from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.destination import Activity, ActivityCategory

class ActivityRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_activity_by_id(self, activity_id: str) -> Optional[Activity]:
        return self.db.query(Activity).filter(Activity.ActivityId == activity_id).first()

    def list_activity_categories(self) -> List[ActivityCategory]:
        return self.db.query(ActivityCategory).order_by(ActivityCategory.CategoryName).all()

    def search_activities(self, city_id: Optional[str] = None, category_id: Optional[str] = None, query: Optional[str] = None) -> List[Activity]:
        q = self.db.query(Activity).filter(Activity.Status == "Active")
        if city_id:
            q = q.filter(Activity.CityId == city_id)
        if category_id:
            q = q.filter(Activity.CategoryId == category_id)
        if query:
            q = q.filter(Activity.Title.ilike(f"%{query}%") | Activity.Description.ilike(f"%{query}%"))
        return q.order_by(Activity.Title).all()
