from sqlalchemy.orm import Session
from app.models.trip import Trip
from app.schemas.trip import TripCreate, TripUpdate, TripOut
from uuid import UUID


def get_trip_by_user(db: Session, user_id: UUID) -> list[Trip] | None:
    """Retrieve all trips for a specific user."""
    return db.query(Trip).filter(Trip.user_id == user_id).all()


def get_trip_by_id(db: Session, trip_id: UUID) -> Trip | None:
    """Retrieve a trip by its ID."""
    return db.query(Trip).filter(Trip.id == trip_id).first()


def create_trip(db: Session, trip: TripCreate, user_id: UUID) -> Trip:
    """Create a new trip."""
    new_trip = Trip(**trip.dict(), user_id=user_id)
    db.add(new_trip)
    db.commit()
    db.refresh(new_trip)
    return new_trip

    
def update_trip(db: Session, trip_id: UUID, trip_update: TripUpdate) -> Trip:
    """Update an existing Trip."""
    trip = db.query(Trip).filter(Trip.id == trip_id).first()
    if not trip:
        return None
    for key, value in trip_update.dict(exclude_unset=True).items():
        setattr(trip, key, value) ## Update only the fields that are set method for class
    db.commit()
    db.refresh(trip)
    return trip


def delete_trip(db: Session, trip_id: UUID) -> None:
    """Delete a trip by its ID."""
    trip = db.query(Trip).filter(Trip.id == trip_id).first()
    if not trip:
        return None
    db.delete(trip)
    db.commit()  # Commit the transaction to remove the trip from the database
    return None

