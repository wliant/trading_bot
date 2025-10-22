from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from src.db import get_db
from src.services.config_service import ConfigService
from .schemas import ConfigItemResponse, ConfigCreateUpdate

router = APIRouter(prefix="/api/alphas/config", tags=["Configuration"])

@router.get("", response_model=List[ConfigItemResponse])
async def get_all_configs(db: Session = Depends(get_db)):
    """
    Get all configuration key-value pairs.
    Returns a list of all configuration items.
    """
    try:
        configs = ConfigService.get_all_configs(db)
        return configs
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get configurations: {str(e)}")

@router.get("/{config_key}", response_model=ConfigItemResponse)
async def get_config_by_key(config_key: str, db: Session = Depends(get_db)):
    """
    Get a specific configuration value by key.
    Returns the configuration item or 404 if not found.
    """
    config = ConfigService.get_config_by_key(db, config_key)
    if not config:
        raise HTTPException(status_code=404, detail=f"Configuration key '{config_key}' not found")
    return config

@router.post("", response_model=ConfigItemResponse)
async def set_config(
    config_data: ConfigCreateUpdate,
    db: Session = Depends(get_db)
):
    """
    Create or update a configuration parameter.
    Config value is stored as JSON.
    """
    try:
        config = ConfigService.set_config(db, config_data.config_key, config_data.config_value)
        return config
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to set configuration: {str(e)}")
