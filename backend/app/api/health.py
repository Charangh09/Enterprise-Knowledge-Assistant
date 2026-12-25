
from fastapi import APIRouter

# Create an API router
router = APIRouter()


@router.get("/")
def health_check():
    return {
        "status": "healthy",
        "message": "Enterprise Knowledge Assistant API is running"
    }


@router.get("/details")
def application_details():
    return {
        "application": "Enterprise Knowledge Assistant",
        "version": "1.0.0",
        "status": "running"
    }
