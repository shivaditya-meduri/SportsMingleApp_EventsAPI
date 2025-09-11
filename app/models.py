from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class EventCreate(BaseModel):
    event_name: str = Field(..., max_length=255)
    sport_type: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = None
    event_location: Optional[str] = Field(None, max_length=255)
    event_address: Optional[str] = Field(None, max_length=500)
    event_startdatetime: Optional[datetime] = None
    event_enddatetime: Optional[datetime] = None
    link: Optional[str] = Field(None, max_length=500)

class EventResponse(BaseModel):
    id: int
    event_name: str
    sport_type: Optional[str]
    description: Optional[str]
    event_location: Optional[str]
    event_address: Optional[str]
    event_startdatetime: Optional[datetime]
    event_enddatetime: Optional[datetime]
    link: Optional[str]
    creation_timestamp: Optional[datetime]
    source: Optional[str]
    created_by_user_id: Optional[str]
    created_by_user_name: Optional[str]
    created_by_user_email: Optional[str]

    class Config:
        from_attributes = True

class UserInfo(BaseModel):
    user_id: str
    user_name: Optional[str] = None
    user_email: Optional[str] = None