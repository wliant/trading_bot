from fastapi import APIRouter, HTTPException
from datetime import datetime
from sqlalchemy import text
from src.db.database import engine

router = APIRouter()

@router.get("/health")
async def health_check():
    """
    Health check endpoint that verifies database connectivity.
    Returns 200 if healthy, 503 if unhealthy.
    """
    try:
        # Test database connection
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "service": "bot_alphas",
            "database": "connected",
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        raise HTTPException(
            status_code=503,
            detail=f"Database connection failed: {str(e)}"
        )
