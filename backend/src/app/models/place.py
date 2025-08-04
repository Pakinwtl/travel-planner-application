from sqlalchemy import Column, String, ForeignKey, Float, Text, Date
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.core.database import Base

class Place(Base):
    __tablename__ = "places"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4) # UUID for unique place identifier
    trip_id = Column(UUID(as_uuid=True), ForeignKey("trips.id"), nullable=False) # Foreign key to Trip
    name = Column(String, nullable=False) # Name of the place
    description = Column(Text, nullable=True) # Description of the place
    latitude = Column(Float, nullable=False) # Latitude of the place
    longitude = Column(Float, nullable=False) # Longitude of the place
    visit_date = Column(Date, nullable=False) # Date of visit
    trip = relationship("Trip", back_populates="places") # Relationship to Trip model
