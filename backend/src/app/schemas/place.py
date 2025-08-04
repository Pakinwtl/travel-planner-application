from pydantic import BaseModel
from datetime import date
from uuid import UUID

class PlaceBase(BaseModel):
    name: str
    description: str | None = None
    latitude: float
    longitude: float
    visit_date: date  # Using string for date to match the SQLAlchemy model

class PlaceCreate(PlaceBase):
    pass

class PlaceUpdate(PlaceBase):
    pass

class PlaceOut(PlaceBase):
    id: UUID
    trip_id: UUID

    class Config:
        orm_mode = True  # This allows Pydantic to work with SQLAlchemy models

        