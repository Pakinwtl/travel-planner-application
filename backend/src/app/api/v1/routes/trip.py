from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services import trip_service
from app.schemas import trip as trip_schemas
from app.schemas import user as user_schemas
from app.core.dependencies import get_current_user

router = APIRouter(prefix="/trips", tags=["trips"])

@router.get("/", response_model=list[trip_schemas.TripOut])
def get_user_trips(
    db: Session = Depends(get_db),
    current_user: user_schemas.UserOut = Depends(get_current_user)
):
    """Get all trips for the current user."""
    return trip_service.get_trip_by_user_service(db, current_user.id)

@router.get("/{trip_id}", response_model=trip_schemas.TripOut)
def get_trip(
    trip_id: str,
    db: Session = Depends(get_db),
    current_user: user_schemas.UserOut = Depends(get_current_user),
):
    """Get a trip by its ID."""
    trip = trip_service.get_trip_by_id_service(db, trip_id)
    if trip.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to access this trip")
    return trip

@router.post("/", response_model=trip_schemas.TripOut)
def create_trip(
    trip: trip_schemas.TripCreate,
    db: Session = Depends(get_db),
    current_user: user_schemas.UserOut = Depends(get_current_user)
):
    """Create a new trip."""
    return trip_service.create_trip_service(db, trip, current_user.id)


@router.put("/{trip_id}", response_model=trip_schemas.TripOut)
def update_trip(
    trip_id: str,
    trip_update: trip_schemas.TripUpdate,
    db: Session = Depends(get_db),
    current_user: user_schemas.UserOut = Depends(get_current_user)
):
    """Update an existing trip."""
    trip = trip_service.get_trip_by_id_service(db, trip_id)
    if trip.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this trip")
    return trip_service.update_trip_service(db, trip_id, trip_update)


@router.delete("/{trip_id}")
def delete_trip(
    trip_id: str,
    db: Session = Depends(get_db),
    current_user: user_schemas.UserOut = Depends(get_current_user)
):
    """Delete a trip by its ID."""
    trip = trip_service.get_trip_by_id_service(db, trip_id)
    if trip.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this trip")
    return trip_service.delete_trip_service(db, trip_id)


