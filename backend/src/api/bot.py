from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.db import get_db
from src.services.bot_service import BotService
from .schemas import BotStatusResponse, BotStatusUpdate

router = APIRouter(prefix="/api/bot", tags=["Bot Control"])

@router.get("/status", response_model=BotStatusResponse)
async def get_bot_status(db: Session = Depends(get_db)):
    """
    Get the current bot status (on/off).
    Returns the singleton bot status record.
    """
    try:
        bot_status = BotService.get_status(db)
        return bot_status
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get bot status: {str(e)}")

@router.post("/status", response_model=BotStatusResponse)
async def update_bot_status(
    status_update: BotStatusUpdate,
    db: Session = Depends(get_db)
):
    """
    Toggle the bot on or off.
    Updates the singleton bot status record.
    """
    try:
        bot_status = BotService.toggle_status(db, status_update.is_active)
        return bot_status
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to update bot status: {str(e)}")
