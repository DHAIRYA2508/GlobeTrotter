from fastapi import APIRouter
from app.api.v1 import (
    auth,
    users,
    trips,
    itinerary,
    destinations,
    activities,
    expenses,
    community,
    calendar,
    admin,
    public
)

api_v1_router = APIRouter()

api_v1_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_v1_router.include_router(users.router, prefix="/users", tags=["Users"])
api_v1_router.include_router(trips.router, prefix="/trips", tags=["Trips"])
api_v1_router.include_router(itinerary.router, prefix="/itinerary", tags=["Itinerary"])
api_v1_router.include_router(destinations.router, prefix="/destinations", tags=["Destinations"])
api_v1_router.include_router(activities.router, prefix="/activities", tags=["Activities"])
api_v1_router.include_router(expenses.router, prefix="/expenses", tags=["Expenses"])
api_v1_router.include_router(community.router, prefix="/community", tags=["Community"])
api_v1_router.include_router(calendar.router, prefix="/calendar", tags=["Calendar"])
api_v1_router.include_router(admin.router, prefix="/admin", tags=["Admin"])
api_v1_router.include_router(public.router, prefix="/public", tags=["Public"])
