from sqlalchemy.orm import Session
from typing import List, Optional
from app.repositories.activity import ActivityRepository
from app.models.destination import Activity, ActivityCategory
from fastapi import HTTPException, status

class ActivityService:
    def __init__(self, db: Session):
        self.repo = ActivityRepository(db)

    def get_activity(self, activity_id: str) -> Activity:
        act = self.repo.get_activity_by_id(activity_id)
        if not act:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Activity not found"
            )
        return act

    def list_categories(self) -> List[ActivityCategory]:
        return self.repo.list_activity_categories()

    def search_activities(self, city_id: Optional[str] = None, category_id: Optional[str] = None, query: Optional[str] = None) -> List[Activity]:
        return self.repo.search_activities(city_id=city_id, category_id=category_id, query=query)
