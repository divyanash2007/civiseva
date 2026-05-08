from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime
from uuid import UUID

class IssueCreate(BaseModel):
    user_id: str
    description: str
    latitude: Optional[float] = None
    longitude: Optional[float] = None

class IssueResponse(BaseModel):
    id: UUID
    user_id: str
    description: str
    image_path: Optional[str]
    latitude: Optional[float]
    longitude: Optional[float]
    authority: Optional[str]
    priority: Optional[int]
    status: str
    authority_response: Optional[str]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    model_config = ConfigDict(from_attributes=True)

class AuthorityUpdate(BaseModel):
    status: Optional[str] = None
    authority_response: Optional[str] = None
