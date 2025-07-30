from pydantic import BaseModel, EmailStr, Field
from uuid import UUID

class UserBase(BaseModel):
    email: EmailStr = Field(..., description="The user's email address")
    
class UserCreate(UserBase):
    username: str = Field(..., min_length=3, max_length=50, description="The user's username")
    password: str = Field(..., min_length=8, description="The user's password")

class UserOut(UserBase):
    id: UUID = Field(..., description="The user's unique identifier")
    username: str = Field(..., description="The user's username")
    
    class Config:
        orm_mode = True  # This allows Pydantic to work with SQLAlchemy models

class Token(BaseModel):
    access_token: str = Field(..., description="The access token for the user")
    token_type: str = Field(..., description="The type of the token, typically 'bearer'")

class TokenData(BaseModel):
    user_id: int = Field(..., description="The unique identifier of the user associated with the token")

