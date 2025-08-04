from pydantic import BaseModel, model_validator, ValidationError
from datetime import date
from uuid import UUID

class TripBase(BaseModel):
    title: str
    description: str | None = None
    start_date: date
    end_date: date
    @model_validator(mode="after")
    def check_dates(self):
        if self.start_date > self.end_date:
            raise ValueError("Start date must be before end date")
        return self
    
class TripCreate(TripBase):
    pass

class TripUpdate(TripBase):
    pass

class TripOut(TripBase):
    id: UUID
    user_id: UUID

    class Config:
        orm_mode = True  # This allows Pydantic to work with SQLAlchemy models        

