from fastapi import APIRouter, HTTPException
from src.services.alphas_client import AlphasClient

router = APIRouter(prefix="/api/alphas", tags=["Alphas Integration"])

@router.get("/health")
async def get_alphas_health():
    """
    Proxy health check request to bot_alphas service.
    Returns the health status from the alphas service.
    """
    client = AlphasClient()
    try:
        health_data = await client.get_health()
        return health_data
    except Exception as e:
        raise HTTPException(
            status_code=503,
            detail=f"Alphas service unavailable: {str(e)}"
        )
