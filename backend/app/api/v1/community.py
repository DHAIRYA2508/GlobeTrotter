from fastapi import APIRouter

router = APIRouter()

@router.get("/feed")
def get_community_feed():
    return {"message": "Community feed"}

@router.post("/posts")
def create_post():
    return {"message": "Create community post"}
