from sqlalchemy.orm import Session
from database import Event, Registration
from schemas import EventCreate, EventUpdate, RegistrationCreate
from typing import List, Optional

# Event CRUD operations
def get_events(db: Session, skip: int = 0, limit: int = 100) -> List[Event]:
    return db.query(Event).offset(skip).limit(limit).all()

def get_event(db: Session, event_id: int) -> Optional[Event]:
    return db.query(Event).filter(Event.id == event_id).first()

def create_event(db: Session, event: EventCreate) -> Event:
    db_event = Event(**event.dict())
    db.add(db_event)
    db.commit()
    db.refresh(db_event)
    return db_event

def update_event(db: Session, event_id: int, event: EventUpdate) -> Optional[Event]:
    db_event = db.query(Event).filter(Event.id == event_id).first()
    if db_event:
        for key, value in event.dict(exclude_unset=True).items():
            setattr(db_event, key, value)
        db.commit()
        db.refresh(db_event)
    return db_event

def delete_event(db: Session, event_id: int) -> bool:
    db_event = db.query(Event).filter(Event.id == event_id).first()
    if db_event:
        db.delete(db_event)
        db.commit()
        return True
    return False

def get_events_by_type(db: Session, event_type: str, skip: int = 0, limit: int = 100) -> List[Event]:
    return db.query(Event).filter(Event.type == event_type).offset(skip).limit(limit).all()

# Registration CRUD operations
def get_registrations(db: Session, skip: int = 0, limit: int = 100) -> List[Registration]:
    return db.query(Registration).offset(skip).limit(limit).all()

def get_registration(db: Session, registration_id: int) -> Optional[Registration]:
    return db.query(Registration).filter(Registration.id == registration_id).first()

def create_registration(db: Session, registration: RegistrationCreate) -> Registration:
    db_registration = Registration(**registration.dict())
    db.add(db_registration)
    db.commit()
    db.refresh(db_registration)
    return db_registration

def delete_registration(db: Session, registration_id: int) -> bool:
    db_registration = db.query(Registration).filter(Registration.id == registration_id).first()
    if db_registration:
        db.delete(db_registration)
        db.commit()
        return True
    return False

def get_registrations_by_student(db: Session, student_id: int) -> List[Registration]:
    return db.query(Registration).filter(Registration.student_id == student_id).all()

def get_registrations_by_event(db: Session, event_id: int) -> List[Registration]:
    return db.query(Registration).filter(Registration.event_id == event_id).all()

def get_event_with_registrations(db: Session, event_id: int) -> Optional[Event]:
    return db.query(Event).filter(Event.id == event_id).first()
