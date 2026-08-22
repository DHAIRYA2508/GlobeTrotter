from fastapi import APIRouter

router = APIRouter()

@router.get("/analytics")
def get_platform_analytics():
    return {"message": "Admin analytics dashboard"}

@router.get("/users")
def list_all_users():
    return {"message": "Admin user management list"}
