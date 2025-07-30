from fastapi import HTTPException
from app.repositories import trip_repo


def get_trip_by_user_service(db, user_id):
    """Retrieve all trips for a specific user."""
    trips = trip_repo.get_trip_by_user(db, user_id)
    if not trips:
        raise HTTPException(status_code=404, detail="No trips found for this user")
    return trips

def get_trip_by_id_service(db, trip_id):
    """Retrieve a trip by its ID."""
    trip = trip_repo.get_trip_by_id(db, trip_id)
    if not trip:
        raise HTTPException(status_code=404, detail="Trip not found")
    return trip

def create_trip_service(db, trip, user_id):
    """Create a new Trip."""
    new_trip = trip_repo.create_trip(db, trip, user_id)
    return new_trip


def update_trip_service(db, trip_id, trip_update):
    """Update an existing Trip."""
    trip = trip_repo.update_trip(db, trip_id, trip_update)
    if not trip:
        raise HTTPException(status_code=404, detail="Trip not found")
    return trip

def delete_trip_service(db, trip_id):
    """Delete a trip by its ID."""
    trip_repo.delete_trip(db, trip_id)
    return {"detail": "Trip deleted successfully"}


