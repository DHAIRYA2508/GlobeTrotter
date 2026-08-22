from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.trip import Trip, TripParticipant, TripStop, StopAccommodation, StopTravelDetail

class TripRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, trip_id: str) -> Optional[Trip]:
        return self.db.query(Trip).filter(Trip.TripId == trip_id).first()

    def get_by_share_token(self, token: str) -> Optional[Trip]:
        return self.db.query(Trip).filter(Trip.ShareToken == token).first()

    def list_by_owner(self, owner_id: str) -> List[Trip]:
        return self.db.query(Trip).filter(Trip.OwnerId == owner_id).order_by(Trip.StartDate.desc()).all()

    def create(self, trip: Trip) -> Trip:
        self.db.add(trip)
        self.db.commit()
        self.db.refresh(trip)
        return trip

    def update(self) -> None:
        self.db.commit()

    def delete(self, trip: Trip) -> None:
        self.db.delete(trip)
        self.db.commit()

    # Stop CRUD
    def get_stop_by_id(self, stop_id: str) -> Optional[TripStop]:
        return self.db.query(TripStop).filter(TripStop.StopId == stop_id).first()

    def list_stops_by_trip(self, trip_id: str) -> List[TripStop]:
        return self.db.query(TripStop).filter(TripStop.TripId == trip_id).order_by(TripStop.SortOrder).all()

    def create_stop(self, stop: TripStop) -> TripStop:
        self.db.add(stop)
        self.db.commit()
        self.db.refresh(stop)
        return stop

    def delete_stop(self, stop: TripStop) -> None:
        self.db.delete(stop)
        self.db.commit()

    # Accommodation CRUD
    def get_accommodation_by_id(self, accommodation_id: str) -> Optional[StopAccommodation]:
        return self.db.query(StopAccommodation).filter(StopAccommodation.AccommodationId == accommodation_id).first()

    def create_accommodation(self, acc: StopAccommodation) -> StopAccommodation:
        self.db.add(acc)
        self.db.commit()
        self.db.refresh(acc)
        return acc

    def delete_accommodation(self, acc: StopAccommodation) -> None:
        self.db.delete(acc)
        self.db.commit()

    # Travel CRUD
    def get_travel_by_id(self, travel_id: str) -> Optional[StopTravelDetail]:
        return self.db.query(StopTravelDetail).filter(StopTravelDetail.TravelId == travel_id).first()

    def create_travel(self, travel: StopTravelDetail) -> StopTravelDetail:
        self.db.add(travel)
        self.db.commit()
        self.db.refresh(travel)
        return travel

    def delete_travel(self, travel: StopTravelDetail) -> None:
        self.db.delete(travel)
        self.db.commit()

    # Participant CRUD
    def get_participant(self, trip_id: str, user_id: str) -> Optional[TripParticipant]:
        return self.db.query(TripParticipant).filter(
            TripParticipant.TripId == trip_id,
            TripParticipant.UserId == user_id
        ).first()

    def add_participant(self, part: TripParticipant) -> TripParticipant:
        self.db.add(part)
        self.db.commit()
        return part
