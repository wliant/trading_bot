from sqlalchemy.orm import Session
from datetime import datetime
from src.models.alpha_status import AlphaStatus

class StatusService:
    """Service layer for alpha status operations."""

    @staticmethod
    def get_status(db: Session) -> AlphaStatus:
        """
        Get the current alphas service status (singleton record).
        Returns the first (and only) AlphaStatus record.
        """
        alpha_status = db.query(AlphaStatus).first()
        if not alpha_status:
            # Create singleton if it doesn't exist
            alpha_status = AlphaStatus(service_name="bot_alphas", is_healthy=True)
            db.add(alpha_status)
            db.commit()
            db.refresh(alpha_status)
        return alpha_status

    @staticmethod
    def update_health(db: Session, is_healthy: bool) -> AlphaStatus:
        """
        Update the health status of the alphas service.
        Updates the singleton AlphaStatus record.
        """
        alpha_status = StatusService.get_status(db)
        alpha_status.is_healthy = is_healthy
        alpha_status.last_health_check = datetime.utcnow()
        alpha_status.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(alpha_status)
        return alpha_status
