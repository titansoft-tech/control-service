from fastapi import APIRouter

router = APIRouter()


@router.get("/health", tags=["health"])
async def health_check():
    """
    Simple health check endpoint.
    Returns a 200 status code if the service is running.
    """
    return {"status": "ok"} 