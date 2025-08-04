from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services import place_service
from app.schemas import place as place_schemas
from app.schemas import user as user_schemas
from app.core.dependencies import get_current_user

router = APIRouter(prefix="/places",tags=["places"])

@router.get("/{trip_id}", response_model=list[place_schemas.PlaceOut])
def get_places(
    trip_id: str,
    db: Session = Depends(get_db),
    current_user: user_schemas.UserOut = Depends(get_current_user)
):
    """Get all places for the current user's trips."""
    return place_service.get_places_by_trip_service(db, trip_id)


@router.get("/{trip_id}/{place_id}", response_model=place_schemas.PlaceOut)
def get_place(
    trip_id: str,
    place_id: str,
    db: Session = Depends(get_db),
    current_user: user_schemas.UserOut = Depends(get_current_user),
):
    """Get a place by its ID."""
    place = place_service.get_place_by_id_service(db, place_id)
    if place.trip.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to access this place")
    return place

@router.post("/{trip_id}", response_model=place_schemas.PlaceOut)
def create_place(
    trip_id: str,
    place: place_schemas.PlaceCreate,
    db: Session = Depends(get_db),
    current_user: user_schemas.UserOut = Depends(get_current_user)
):
    """Create a new place."""
    return place_service.create_place_service(db, place, trip_id)

@router.put("/{trip_id}/{place_id}", response_model=place_schemas.PlaceOut)
def update_place(
    trip_id: str,
    place_id: str,
    place_update: place_schemas.PlaceUpdate,
    db: Session = Depends(get_db),
    current_user: user_schemas.UserOut = Depends(get_current_user)
):
    """Update an existing place."""
    place = place_service.get_place_by_id_service(db, place_id)
    if place.trip.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this place")
    return place_service.update_place_service(db, place_id, place_update)

@router.delete("/{trip_id}/{place_id}")
def delete_place(
    trip_id: str,
    place_id: str,
    db: Session = Depends(get_db),
    current_user: user_schemas.UserOut = Depends(get_current_user)
):
    """Delete a place."""
    place = place_service.get_place_by_id_service(db, place_id)
    if place.trip.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this place")
    place_service.delete_place_service(db, place_id)
    return {"message": "Place deleted successfully"}

