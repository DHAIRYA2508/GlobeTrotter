from fastapi import APIRouter

router = APIRouter()

@router.get("/{trip_id}")
def get_itinerary(trip_id: str):
    return {"message": f"Itinerary for trip {trip_id}"}

@router.post("/{trip_id}/items")
def add_itinerary_item(trip_id: str):
    return {"message": f"Add itinerary item to trip {trip_id}"}
