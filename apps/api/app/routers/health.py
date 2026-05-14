from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def health_check():
    return {
        "status": "ok",
        "timestamp": "2026-05-14T12:00:00Z",
        "version": "1.0.0",
        "environment": "development"
    }