from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from datetime import datetime
import json
from typing import List, Dict, Any, Optional
from src.models.alpha_config import AlphaConfig

class ConfigService:
    """Service layer for alpha configuration operations."""

    @staticmethod
    def get_all_configs(db: Session) -> List[AlphaConfig]:
        """
        Get all configuration key-value pairs.
        Returns list of all AlphaConfig records.
        """
        return db.query(AlphaConfig).all()

    @staticmethod
    def get_config_by_key(db: Session, config_key: str) -> Optional[AlphaConfig]:
        """
        Get a specific configuration by key.
        Returns the AlphaConfig record or None if not found.
        """
        return db.query(AlphaConfig).filter(AlphaConfig.config_key == config_key).first()

    @staticmethod
    def set_config(db: Session, config_key: str, config_value: Dict[str, Any]) -> AlphaConfig:
        """
        Create or update a configuration parameter.
        Config value is stored as JSON string.
        """
        # Convert dict to JSON string
        value_json = json.dumps(config_value)

        # Check if config exists
        existing_config = ConfigService.get_config_by_key(db, config_key)

        if existing_config:
            # Update existing
            existing_config.config_value = value_json
            existing_config.updated_at = datetime.utcnow()
            db.commit()
            db.refresh(existing_config)
            return existing_config
        else:
            # Create new
            new_config = AlphaConfig(
                config_key=config_key,
                config_value=value_json
            )
            db.add(new_config)
            try:
                db.commit()
                db.refresh(new_config)
                return new_config
            except IntegrityError:
                db.rollback()
                raise ValueError(f"Configuration key '{config_key}' already exists")
