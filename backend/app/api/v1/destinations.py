from fastapi import APIRouter

router = APIRouter()

@router.get("/cities")
def search_cities():
    return {"message": "Master city search"}

@router.get("/countries")
def get_countries():
    return {"message": "Master country listing"}
