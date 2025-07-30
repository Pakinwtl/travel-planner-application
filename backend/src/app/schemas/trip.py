from pydantic import BaseModel
from datetime import date
from uuid import UUID

class TripBase(BaseModel):
    title: str
    description: str | None = None
    start_date: date
    end_date: date

class TripCreate(TripBase):
    pass

class TripUpdate(TripBase):
    pass

class TripOut(TripBase):
    id: UUID
    user_id: UUID

    class Config:
        orm_mode = True  # This allows Pydantic to work with SQLAlchemy models        