from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
import app.models  # Import all ORM models to register mappers
from app.api.v1.router import api_v1_router

app = FastAPI(
    title=settings.APP_NAME,
    description="GlobeTrotter Multi-City Travel Planning API",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS Middleware
allowed_origins = list(set(settings.CORS_ORIGINS + ["http://localhost:5174", "http://127.0.0.1:5174", "http://localhost:5173", "http://127.0.0.1:5173"]))
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API v1 routes
app.include_router(api_v1_router, prefix="/api/v1")

@app.get("/", tags=["Health Check"])
def health_check():
    return {
        "status": "online",
        "app": settings.APP_NAME,
        "environment": settings.ENVIRONMENT,
        "database": settings.DB_NAME
    }
