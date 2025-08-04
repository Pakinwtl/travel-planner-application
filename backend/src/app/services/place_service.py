from fastapi import HTTPException, status
from app.repositories import place_repo

def get_places_by_trip_service(db, trip_id):
    """Retrieve all places for a specific trip."""
    places = place_repo.get_places_by_trip(db, trip_id)
    if not places:
        raise HTTPException(status_code=404, detail="No places found for this trip")
    return places

def get_place_by_id_service(db, place_id):
    """Retrieve a place by its ID."""
    place = place_repo.get_place_by_id(db, place_id)
    if not place:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Place not found")
    return place

def create_place_service(db, place, trip_id):
    """Create a new place."""
    new_place = place_repo.create_place(db, place, trip_id)
    if not new_place:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Failed to create place")
    return new_place

def update_place_service(db, place_id, place_update):
    """Update an existing place."""
    place = place_repo.update_place(db, place_id, place_update)
    if not place:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Place not found")
    return place

def delete_place_service(db, place_id):
    """Delete a place by its ID."""
    place_repo.delete_place(db, place_id)
    return {"detail": "Place deleted successfully"}


