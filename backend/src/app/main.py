from fastapi import FastAPI
from app.api.v1 import auth 

app = FastAPI()

app.include_router(auth.router , prefix="/api/v1", tags=["auth"])

@app.get("/health")
async def health_check():
    return {"message": "Hello, World! Tar"}

