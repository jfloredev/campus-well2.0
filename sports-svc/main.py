from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.openapi.utils import get_openapi
from sqlalchemy.orm import Session
from typing import List
import crud
import schemas
from database import get_db, engine, Base

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Sports Events Management API",
    description="A FastAPI service for managing sports and academic events with student registrations",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Custom OpenAPI schema for better Swagger documentation
def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title="Sports Events Management API",
        version="1.0.0",
        description="API for managing sports and academic events with student registrations. This microservice handles event creation, registration management, and provides comprehensive event data.",
        routes=app.routes,
    )
    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi

# Health check endpoint
@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "healthy", "service": "sports-svc"}

# Event endpoints
@app.get("/events", response_model=List[schemas.Event], tags=["Events"])
def read_events(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of records to return"),
    db: Session = Depends(get_db)
):
    """Get all events with pagination"""
    events = crud.get_events(db, skip=skip, limit=limit)
    return events

@app.get("/events/type/{event_type}", response_model=List[schemas.Event], tags=["Events"])
def read_events_by_type(
    event_type: str,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    """Get events filtered by type (sport, academic, cultural)"""
    events = crud.get_events_by_type(db, event_type=event_type, skip=skip, limit=limit)
    return events

@app.get("/events/{event_id}", response_model=schemas.EventWithRegistrations, tags=["Events"])
def read_event(event_id: int, db: Session = Depends(get_db)):
    """Get a specific event with its registrations"""
    db_event = crud.get_event_with_registrations(db, event_id=event_id)
    if db_event is None:
        raise HTTPException(status_code=404, detail="Event not found")
    return db_event

@app.post("/events", response_model=schemas.Event, status_code=201, tags=["Events"])
def create_event(event: schemas.EventCreate, db: Session = Depends(get_db)):
    """Create a new event"""
    return crud.create_event(db=db, event=event)

@app.put("/events/{event_id}", response_model=schemas.Event, tags=["Events"])
def update_event(event_id: int, event: schemas.EventUpdate, db: Session = Depends(get_db)):
    """Update an existing event"""
    db_event = crud.update_event(db, event_id=event_id, event=event)
    if db_event is None:
        raise HTTPException(status_code=404, detail="Event not found")
    return db_event

@app.delete("/events/{event_id}", tags=["Events"])
def delete_event(event_id: int, db: Session = Depends(get_db)):
    """Delete an event and all its registrations"""
    success = crud.delete_event(db, event_id=event_id)
    if not success:
        raise HTTPException(status_code=404, detail="Event not found")
    return {"message": "Event deleted successfully"}

# Registration endpoints
@app.get("/registrations", response_model=List[schemas.RegistrationWithEvent], tags=["Registrations"])
def read_registrations(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    """Get all registrations with pagination"""
    registrations = crud.get_registrations(db, skip=skip, limit=limit)
    return registrations

@app.get("/registrations/student/{student_id}", response_model=List[schemas.RegistrationWithEvent], tags=["Registrations"])
def read_student_registrations(student_id: int, db: Session = Depends(get_db)):
    """Get all registrations for a specific student"""
    registrations = crud.get_registrations_by_student(db, student_id=student_id)
    return registrations

@app.get("/registrations/event/{event_id}", response_model=List[schemas.Registration], tags=["Registrations"])
def read_event_registrations(event_id: int, db: Session = Depends(get_db)):
    """Get all registrations for a specific event"""
    registrations = crud.get_registrations_by_event(db, event_id=event_id)
    return registrations

@app.post("/registrations", response_model=schemas.Registration, status_code=201, tags=["Registrations"])
def create_registration(registration: schemas.RegistrationCreate, db: Session = Depends(get_db)):
    """Register a student for an event"""
    # Check if event exists
    event = crud.get_event(db, event_id=registration.event_id)
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    
    try:
        return crud.create_registration(db=db, registration=registration)
    except Exception as e:
        if "Duplicate entry" in str(e):
            raise HTTPException(status_code=400, detail="Student already registered for this event")
        raise HTTPException(status_code=500, detail="Registration failed")

@app.delete("/registrations/{registration_id}", tags=["Registrations"])
def delete_registration(registration_id: int, db: Session = Depends(get_db)):
    """Cancel a registration"""
    success = crud.delete_registration(db, registration_id=registration_id)
    if not success:
        raise HTTPException(status_code=404, detail="Registration not found")
    return {"message": "Registration cancelled successfully"}

# Statistics endpoints
@app.get("/stats/events-count", tags=["Statistics"])
def get_events_count(db: Session = Depends(get_db)):
    """Get total number of events by type"""
    from sqlalchemy import func
    from database import Event
    
    stats = db.query(Event.type, func.count(Event.id)).group_by(Event.type).all()
    return {"events_by_type": {event_type: count for event_type, count in stats}}

@app.get("/stats/registrations-count", tags=["Statistics"])
def get_registrations_count(db: Session = Depends(get_db)):
    """Get total number of registrations"""
    from sqlalchemy import func
    from database import Registration
    
    total = db.query(func.count(Registration.id)).scalar()
    return {"total_registrations": total}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
