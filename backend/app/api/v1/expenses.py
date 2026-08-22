from fastapi import APIRouter

router = APIRouter()

@router.get("/{trip_id}")
def get_trip_expenses(trip_id: str):
    return {"message": f"Expenses for trip {trip_id}"}

@router.post("/{trip_id}")
def log_expense(trip_id: str):
    return {"message": f"Log expense for trip {trip_id}"}
