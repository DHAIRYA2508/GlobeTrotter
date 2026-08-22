from fastapi import APIRouter

router = APIRouter()

@router.get("/profile")
def get_user_profile():
    return {"message": "User profile details"}

@router.put("/profile")
def update_user_profile():
    return {"message": "Update user profile"}
