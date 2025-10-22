from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from .base import Base

class AlphaStatus(Base):
    __tablename__ = "alpha_status"

    id = Column(Integer, primary_key=True, index=True)
    service_name = Column(String(100), nullable=False, default="bot_alphas")
    is_healthy = Column(Boolean, nullable=False, default=True)
    last_health_check = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
