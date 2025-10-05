from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List

# Event schemas
class EventBase(BaseModel):
    name: str
    type: str
    date: datetime
    location: str

class EventCreate(EventBase):
    pass

class EventUpdate(BaseModel):
    name: Optional[str] = None
    type: Optional[str] = None
    date: Optional[datetime] = None
    location: Optional[str] = None

class Event(EventBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Registration schemas
class RegistrationBase(BaseModel):
    student_id: int
    event_id: int

class RegistrationCreate(RegistrationBase):
    pass

class Registration(RegistrationBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Response schemas
class EventWithRegistrations(Event):
    registrations: List[Registration] = []

class RegistrationWithEvent(Registration):
    event: Event
