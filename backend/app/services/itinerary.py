from datetime import timedelta
from sqlalchemy.orm import Session
from typing import List, Optional
from app.repositories.itinerary import ItineraryRepository
from app.repositories.trip import TripRepository
from app.repositories.activity import ActivityRepository
from app.models.itinerary import ItineraryDay, ItineraryItem
from app.schemas.itinerary import ItineraryItemCreate, ItineraryItemUpdate, ItineraryDayCreate
from fastapi import HTTPException, status
import uuid

class ItineraryService:
    def __init__(self, db: Session):
        self.repo = ItineraryRepository(db)
        self.trip_repo = TripRepository(db)
        self.activity_repo = ActivityRepository(db)

    def _verify_trip_access(self, trip_id: str, user_id: str) -> None:
        trip = self.trip_repo.get_by_id(trip_id)
        if not trip:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Trip not found")
        if trip.OwnerId != user_id:
            part = self.trip_repo.get_participant(trip_id, user_id)
            if not part:
                raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")

    def get_trip_itinerary(self, trip_id: str, user_id: str) -> List[ItineraryDay]:
        self._verify_trip_access(trip_id, user_id)
        stops = self.trip_repo.list_stops_by_trip(trip_id)
        days = []
        for stop in stops:
            stop_days = self.repo.list_days_by_stop(stop.StopId)
            if not stop_days:
                current_date = stop.StartDate
                day_num = 1
                city_name = stop.city.CityName if (hasattr(stop, 'city') and stop.city) else "City"
                while current_date <= stop.EndDate:
                    new_day = ItineraryDay(
                        DayId=str(uuid.uuid4()),
                        StopId=stop.StopId,
                        DayNumber=day_num,
                        Date=current_date,
                        Title=f"{city_name} - Day {day_num}",
                        Notes=""
                    )
                    self.repo.create_day(new_day)
                    stop_days.append(new_day)
                    current_date += timedelta(days=1)
                    day_num += 1
            days.extend(stop_days)
        return days

    def create_day(self, stop_id: str, trip_id: str, user_id: str, schema: ItineraryDayCreate) -> ItineraryDay:
        self._verify_trip_access(trip_id, user_id)
        stop = self.trip_repo.get_stop_by_id(stop_id)
        if not stop or stop.TripId != trip_id:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Trip stop not found")

        # Check if day number or date already exists
        existing = self.repo.get_day_by_stop_and_number(stop_id, schema.DayNumber)
        if existing:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Day number already exists for this stop")

        new_day = ItineraryDay(
            DayId=str(uuid.uuid4()),
            StopId=stop_id,
            DayNumber=schema.DayNumber,
            Date=schema.Date,
            Title=schema.Title,
            Notes=schema.Notes
        )
        return self.repo.create_day(new_day)

    def get_days_by_stop(self, stop_id: str, trip_id: str, user_id: str) -> List[ItineraryDay]:
        self._verify_trip_access(trip_id, user_id)
        return self.repo.list_days_by_stop(stop_id)

    def create_item(self, day_id: str, trip_id: str, user_id: str, schema: ItineraryItemCreate) -> ItineraryItem:
        self._verify_trip_access(trip_id, user_id)
        day = self.repo.get_day_by_id(day_id)
        if not day:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Itinerary day not found")

        # Map details from MasterActivity if provided
        custom_title = schema.CustomTitle
        estimated_cost = schema.EstimatedCost
        duration = schema.DurationMinutes

        if schema.MasterActivityId:
            activity = self.activity_repo.get_activity_by_id(schema.MasterActivityId)
            if activity:
                custom_title = activity.Title
                estimated_cost = activity.EstimatedCost
                duration = int(activity.DurationMinutes)

        new_item = ItineraryItem(
            ItemId=str(uuid.uuid4()),
            DayId=day_id,
            MasterActivityId=schema.MasterActivityId,
            CustomTitle=custom_title,
            Notes=schema.Notes,
            StartTime=schema.StartTime,
            EndTime=schema.EndTime,
            DurationMinutes=duration,
            EstimatedCost=estimated_cost,
            ActualCost=schema.ActualCost,
            Currency=schema.Currency,
            SequenceOrder=schema.SequenceOrder,
            Status=schema.Status
        )
        return self.repo.create_item(new_item)

    def update_item(self, item_id: str, trip_id: str, user_id: str, schema: ItineraryItemUpdate) -> ItineraryItem:
        self._verify_trip_access(trip_id, user_id)
        item = self.repo.get_item_by_id(item_id)
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Itinerary item not found")

        for field, value in schema.model_dump(exclude_unset=True).items():
            setattr(item, field, value)
        self.repo.commit()
        return item

    def delete_item(self, item_id: str, trip_id: str, user_id: str) -> None:
        self._verify_trip_access(trip_id, user_id)
        item = self.repo.get_item_by_id(item_id)
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Itinerary item not found")
        self.repo.delete_item(item)
