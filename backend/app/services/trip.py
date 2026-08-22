from sqlalchemy.orm import Session
from typing import List, Optional
from app.repositories.trip import TripRepository
from app.models.trip import Trip, TripStop, StopAccommodation, StopTravelDetail, TripParticipant
from app.schemas.trip import TripCreate, TripUpdate, TripStopCreate, StopAccommodationCreate, StopTravelDetailCreate, TripStopOrderUpdate
from fastapi import HTTPException, status
import uuid
from datetime import date

class TripService:
    def __init__(self, db: Session):
        self.repo = TripRepository(db)

    def get_trip(self, trip_id: str, user_id: str) -> Trip:
        trip = self.repo.get_by_id(trip_id)
        if not trip:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Trip not found"
            )

        # Check ownership or participant
        if trip.OwnerId != user_id:
            part = self.repo.get_participant(trip_id, user_id)
            if not part:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="You do not have access to this trip"
                )
        return trip

    def get_public_trip(self, trip_id: str) -> Trip:
        trip = self.repo.get_by_id(trip_id)
        if not trip:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Trip not found"
            )
        if trip.Visibility != "Public":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="This trip is private"
            )
        return trip

    def list_user_trips(self, user_id: str) -> List[Trip]:
        return self.repo.list_by_owner(user_id)

    def create_trip(self, user_id: str, schema: TripCreate) -> Trip:
        if schema.EndDate < schema.StartDate:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Trip End date cannot be before Start date"
            )

        new_trip = Trip(
            TripId=str(uuid.uuid4()),
            OwnerId=user_id,
            Title=schema.Title,
            Description=schema.Description,
            StartDate=schema.StartDate,
            EndDate=schema.EndDate,
            Budget=schema.Budget,
            Currency=schema.Currency,
            CoverImagePath=schema.CoverImagePath,
            Visibility=schema.Visibility,
            ShareToken=str(uuid.uuid4().hex),
            Status=schema.Status,
            CreatedBy=user_id
        )
        return self.repo.create(new_trip)

    def update_trip(self, trip_id: str, user_id: str, schema: TripUpdate) -> Trip:
        trip = self.get_trip(trip_id, user_id)
        
        # Validate dates if updated
        new_start = schema.StartDate or trip.StartDate
        new_end = schema.EndDate or trip.EndDate
        if new_end < new_start:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Trip End date cannot be before Start date"
            )

        for field, value in schema.model_dump(exclude_unset=True).items():
            setattr(trip, field, value)
        
        trip.UpdatedBy = user_id
        self.repo.update()
        return trip

    def delete_trip(self, trip_id: str, user_id: str) -> None:
        trip = self.get_trip(trip_id, user_id)
        if trip.OwnerId != user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Only the trip owner can delete it"
            )
        self.repo.delete(trip)

    # Stop CRUD
    def add_stop(self, trip_id: str, user_id: str, schema: TripStopCreate) -> TripStop:
        trip = self.get_trip(trip_id, user_id)

        # Date validations
        if schema.EndDate < schema.StartDate:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Stop End date cannot be before Start date"
            )
        if schema.StartDate < trip.StartDate or schema.EndDate > trip.EndDate:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Stop dates must be within overall trip dates"
            )

        # Create stop
        new_stop = TripStop(
            StopId=str(uuid.uuid4()),
            TripId=trip_id,
            CityId=schema.CityId,
            StartDate=schema.StartDate,
            EndDate=schema.EndDate,
            SortOrder=schema.SortOrder,
            Notes=schema.Notes
        )
        return self.repo.create_stop(new_stop)

    def update_stop(self, trip_id: str, stop_id: str, user_id: str, schema: TripStopCreate) -> TripStop:
        trip = self.get_trip(trip_id, user_id)
        stop = self.repo.get_stop_by_id(stop_id)
        if not stop or stop.TripId != trip_id:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Trip stop not found"
            )

        if schema.EndDate < schema.StartDate:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Stop End date cannot be before Start date"
            )
        if schema.StartDate < trip.StartDate or schema.EndDate > trip.EndDate:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Stop dates must be within overall trip dates"
            )

        for field, value in schema.model_dump().items():
            setattr(stop, field, value)
        self.repo.update()
        return stop

    def delete_stop(self, trip_id: str, stop_id: str, user_id: str) -> None:
        self.get_trip(trip_id, user_id)
        stop = self.repo.get_stop_by_id(stop_id)
        if not stop or stop.TripId != trip_id:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Trip stop not found"
            )
        self.repo.delete_stop(stop)

    def reorder_stops(self, trip_id: str, user_id: str, orders: List[TripStopOrderUpdate]) -> List[TripStop]:
        self.get_trip(trip_id, user_id)
        for ord_info in orders:
            stop = self.repo.get_stop_by_id(ord_info.StopId)
            if stop and stop.TripId == trip_id:
                stop.SortOrder = ord_info.SortOrder
        self.repo.update()
        return self.repo.list_stops_by_trip(trip_id)

    # Accommodation CRUD
    def add_accommodation(self, trip_id: str, stop_id: str, user_id: str, schema: StopAccommodationCreate) -> StopAccommodation:
        self.get_trip(trip_id, user_id)
        stop = self.repo.get_stop_by_id(stop_id)
        if not stop or stop.TripId != trip_id:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Stop not found")

        if schema.CheckOutDate < schema.CheckInDate:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Check-out date cannot be before check-in")

        new_acc = StopAccommodation(
            AccommodationId=str(uuid.uuid4()),
            StopId=stop_id,
            HotelName=schema.HotelName,
            Address=schema.Address,
            CheckInDate=schema.CheckInDate,
            CheckOutDate=schema.CheckOutDate,
            Cost=schema.Cost,
            Currency=schema.Currency,
            BookingReference=schema.BookingReference,
            Notes=schema.Notes,
            Status=schema.Status
        )
        return self.repo.create_accommodation(new_acc)

    def delete_accommodation(self, trip_id: str, accommodation_id: str, user_id: str) -> None:
        self.get_trip(trip_id, user_id)
        acc = self.repo.get_accommodation_by_id(accommodation_id)
        if not acc:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Accommodation not found")
        
        stop = self.repo.get_stop_by_id(acc.StopId)
        if not stop or stop.TripId != trip_id:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid stop association")

        self.repo.delete_accommodation(acc)

    # Travel CRUD
    def add_travel(self, trip_id: str, departure_stop_id: str, user_id: str, schema: StopTravelDetailCreate) -> StopTravelDetail:
        self.get_trip(trip_id, user_id)
        dep_stop = self.repo.get_stop_by_id(departure_stop_id)
        arr_stop = self.repo.get_stop_by_id(schema.ArrivalStopId)
        if not dep_stop or dep_stop.TripId != trip_id or not arr_stop or arr_stop.TripId != trip_id:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Stops not found or belong to another trip")

        if schema.ArrivalTime < schema.DepartureTime:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Arrival time cannot be before departure")

        new_travel = StopTravelDetail(
            TravelId=str(uuid.uuid4()),
            DepartureStopId=departure_stop_id,
            ArrivalStopId=schema.ArrivalStopId,
            TransportType=schema.TransportType,
            DepartureTime=schema.DepartureTime,
            ArrivalTime=schema.ArrivalTime,
            Carrier=schema.Carrier,
            BookingReference=schema.BookingReference,
            Cost=schema.Cost,
            Currency=schema.Currency,
            Notes=schema.Notes
        )
        return self.repo.create_travel(new_travel)

    def delete_travel(self, trip_id: str, travel_id: str, user_id: str) -> None:
        self.get_trip(trip_id, user_id)
        travel = self.repo.get_travel_by_id(travel_id)
        if not travel:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Travel detail not found")

        self.repo.delete_travel(travel)
