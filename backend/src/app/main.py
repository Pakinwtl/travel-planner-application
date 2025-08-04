from fastapi import FastAPI
from app.api.v1.routes import auth 
from app.api.v1.routes import trip
from app.api.v1.routes import place

app = FastAPI()

app.include_router(auth.router , prefix="/api/v1", tags=["auth"]) ## Include auth router
app.include_router(trip.router, prefix="/api/v1", tags=["trips"]) ## Include trip router
app.include_router(place.router, prefix="/api/v1", tags=["places"]) ## Include place router

@app.get("/health")
async def health_check():
    return {"message": "Hello, World! Tar"}

