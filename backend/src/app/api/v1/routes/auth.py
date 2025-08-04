from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services import auth as auth_service
from app.schemas import user as user_schemas
from app.core.dependencies import get_current_user

router = APIRouter(prefix="/auth", tags=["auth"])

@router.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"message": "Hello, World! Tar"}

@router.get("/me", response_model=user_schemas.UserOut)
def get_current_user(
    current_user: user_schemas.UserOut = Depends(get_current_user)
):
    """Get the current authenticated user."""
    return current_user

@router.post("/register", response_model=user_schemas.UserOut)
def register(
    user: user_schemas.UserCreate,
    db: Session = Depends(get_db)
):
    """Register a new user."""
    return auth_service.register_user(db, user)

@router.post("/login", response_model=user_schemas.Token)
def login(
    data: user_schemas.UserCreate,
    db: Session = Depends(get_db)
):
    token, user = auth_service.authenticate_user(db, data.username, data.password)
    return user_schemas.Token(
        access_token=token,
        token_type="bearer"
    )
