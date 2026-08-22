from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_trips():
    return {"message": "List user trips"}

@router.post("/")
def create_trip():
    return {"message": "Create new trip"}

@router.get("/{trip_id}")
def get_trip_details(trip_id: str):
    return {"message": f"Details for trip {trip_id}"}
