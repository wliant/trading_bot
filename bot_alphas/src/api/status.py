from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.db import get_db
from src.services.status_service import StatusService
from .schemas import AlphaStatusResponse

router = APIRouter(prefix="/api/alphas", tags=["Service Status"])

@router.get("/status", response_model=AlphaStatusResponse)
async def get_alphas_status(db: Session = Depends(get_db)):
    """
    Get the current health status of the alphas service.
    Returns the singleton alpha status record.
    """
    try:
        alpha_status = StatusService.get_status(db)
        return alpha_status
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get alphas status: {str(e)}")
