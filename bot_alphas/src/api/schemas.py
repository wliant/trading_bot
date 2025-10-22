from pydantic import BaseModel
from datetime import datetime
from typing import Dict, Any

class AlphaStatusResponse(BaseModel):
    """Response schema for alpha status."""
    id: int
    service_name: str
    is_healthy: bool
    last_health_check: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class ConfigItemResponse(BaseModel):
    """Response schema for configuration item."""
    id: int
    config_key: str
    config_value: str  # JSON string
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class ConfigCreateUpdate(BaseModel):
    """Request schema for creating/updating configuration."""
    config_key: str
    config_value: Dict[str, Any]
