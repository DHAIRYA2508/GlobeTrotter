from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.itinerary import ItineraryDay, ItineraryItem

class ItineraryRepository:
    def __init__(self, db: Session):
        self.db = db

    # Day CRUD
    def get_day_by_id(self, day_id: str) -> Optional[ItineraryDay]:
        return self.db.query(ItineraryDay).filter(ItineraryDay.DayId == day_id).first()

    def get_day_by_stop_and_number(self, stop_id: str, day_number: int) -> Optional[ItineraryDay]:
        return self.db.query(ItineraryDay).filter(
            ItineraryDay.StopId == stop_id,
            ItineraryDay.DayNumber == day_number
        ).first()

    def list_days_by_stop(self, stop_id: str) -> List[ItineraryDay]:
        return self.db.query(ItineraryDay).filter(ItineraryDay.StopId == stop_id).order_by(ItineraryDay.DayNumber).all()

    def create_day(self, day: ItineraryDay) -> ItineraryDay:
        self.db.add(day)
        self.db.commit()
        self.db.refresh(day)
        return day

    # Item CRUD
    def get_item_by_id(self, item_id: str) -> Optional[ItineraryItem]:
        return self.db.query(ItineraryItem).filter(ItineraryItem.ItemId == item_id).first()

    def list_items_by_day(self, day_id: str) -> List[ItineraryItem]:
        return self.db.query(ItineraryItem).filter(ItineraryItem.DayId == day_id).order_by(ItineraryItem.SequenceOrder).all()

    def create_item(self, item: ItineraryItem) -> ItineraryItem:
        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)
        return item

    def delete_item(self, item: ItineraryItem) -> None:
        self.db.delete(item)
        self.db.commit()

    def commit(self) -> None:
        self.db.commit()
