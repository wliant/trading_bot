from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class BotStatusResponse(BaseModel):
    """Response schema for bot status."""
    id: int
    is_active: bool
    last_toggled_at: Optional[datetime]
    updated_at: datetime

    class Config:
        from_attributes = True

class BotStatusUpdate(BaseModel):
    """Request schema for updating bot status."""
    is_active: bool
