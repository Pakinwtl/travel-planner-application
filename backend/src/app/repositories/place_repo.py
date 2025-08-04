from sqlalchemy.orm import Session
from app.models.place import Place
from app.schemas.place import PlaceCreate, PlaceUpdate
from uuid import UUID

def get_places_by_trip(db: Session, trip_id: UUID) -> list[Place] | None:
    """Retrieve all places for a specific trip."""
    return db.query(Place).filter(Place.trip_id == trip_id).all()

def get_place_by_id(db: Session, place_id: UUID) -> Place | None:
    """Retrieve a place by its ID."""
    return db.query(Place).filter(Place.id == place_id).first()

def create_place(db: Session, place: PlaceCreate, trip_id: UUID) -> Place:
    """Create a new place."""
    new_place = Place(**place.dict(), trip_id=trip_id)
    db.add(new_place)
    db.commit()
    db.refresh(new_place)
    return new_place   

def update_place(db: Session, place_id: UUID, place_update: PlaceUpdate) -> Place:
    """Update an existing place."""
    place = db.query(Place).filter(Place.id == place_id).first()
    if not place:
        return None
    for key, value in place_update.dict(exclude_unset=True).items():
        setattr(place, key, value)  # Update only the fields that are set
    db.commit()
    db.refresh(place)
    return place

def delete_place(db: Session, place_id: UUID) -> None:
    """Delete a place by its ID."""
    place = db.query(Place).filter(Place.id == place_id).first()
    if not place:
        return None
    db.delete(place)
    db.commit()  # Commit the transaction to remove the place from the database
    return None




