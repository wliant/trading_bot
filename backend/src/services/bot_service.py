from sqlalchemy.orm import Session
from datetime import datetime
from src.models.bot_status import BotStatus

class BotService:
    """Service layer for bot status operations."""

    @staticmethod
    def get_status(db: Session) -> BotStatus:
        """
        Get the current bot status (singleton record).
        Returns the first (and only) BotStatus record.
        """
        bot_status = db.query(BotStatus).first()
        if not bot_status:
            # Create singleton if it doesn't exist
            bot_status = BotStatus(is_active=False)
            db.add(bot_status)
            db.commit()
            db.refresh(bot_status)
        return bot_status

    @staticmethod
    def toggle_status(db: Session, is_active: bool) -> BotStatus:
        """
        Toggle the bot on or off.
        Updates the singleton BotStatus record.
        """
        bot_status = BotService.get_status(db)
        bot_status.is_active = is_active
        bot_status.last_toggled_at = datetime.utcnow()
        bot_status.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(bot_status)
        return bot_status
