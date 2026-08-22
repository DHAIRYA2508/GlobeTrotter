from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def search_activities():
    return {"message": "Master activity search"}

@router.get("/categories")
def get_activity_categories():
    return {"message": "Activity categories"}
