import uuid

from datetime import datetime , timezone

from sqlalchemy import String , Float , DateTime , Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped , mapped_column

from app.database import Base

class Incident(Base):
    
    __tablename__ = "incidents"

    id : Mapped[uuid.UUID] = mapped_column(UUID(as_uuid = True) , primary_key = True , default = uuid.uuid4)
    
    vision_incident_id : Mapped[int] = mapped_column(Integer)

    camera_id : Mapped[str] = mapped_column(String(100))
    
    incident_type : Mapped[str] = mapped_column(String(100))
    
    risk_score : Mapped[float] = mapped_column(Float)
    
    confidence : Mapped[float] = mapped_column(Float)
    
    decision_source : Mapped[str] = mapped_column(String(100))
    
    crowd_score : Mapped[float] = mapped_column(Float)
    
    latitude : Mapped[float] = mapped_column(Float)
    
    longitude : Mapped[float] = mapped_column(Float)
    
    snapshot_url : Mapped[str | None] = mapped_column(String(500) , nullable = True)
    
    status : Mapped[str] = mapped_column(String(30) , nullable = False ,  default = "reported")
    
    created_at : Mapped[datetime] = mapped_column(DateTime(timezone=True) , default = lambda: datetime.now(timezone.utc))
    
    resolved_at : Mapped[datetime | None] = mapped_column(DateTime(timezone=True) , nullable=True , default=None)