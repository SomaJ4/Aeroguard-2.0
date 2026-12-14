from pydantic import BaseModel
from datetime import datetime
from uuid import UUID

class IncidentCreate(BaseModel):
    vision_incident_id : int
    camera_id : str
    incident_type : str
    risk_score : float
    confidence : float
    decision_source : str
    crowd_score : float
    latitude : float
    longitude : float
    snapshot_url : str | None = None

class IncidentResponse(BaseModel):
    id: UUID
    vision_incident_id : int
    camera_id : str
    incident_type : str
    risk_score : float
    confidence : float
    decision_source : str
    crowd_score : float
    latitude : float
    longitude : float
    snapshot_url: str | None
    status : str
    created_at:datetime
    resolved_at: datetime | None

    model_config = {"from_attributes":True}

class IncidentUpdate(BaseModel):
    status: str