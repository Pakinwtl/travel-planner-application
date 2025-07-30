from fastapi import FastAPI
from app.api.v1 import auth 
from app.api.v1.routes import trip

app = FastAPI()

app.include_router(auth.router , prefix="/api/v1", tags=["auth"]) ## Include auth router
app.include_router(trip.router, prefix="/api/v1", tags=["trips"]) ## Include trip router

@app.get("/health")
async def health_check():
    return {"message": "Hello, World! Tar"}
