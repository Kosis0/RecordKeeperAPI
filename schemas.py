from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Optional
from datetime import datetime

# --- User & Auth Schemas ---
class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    email: str
    role: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

class Token(BaseModel):
    access_token: str
    token_type: str

# --- Record CRUD Schemas ---
class RecordCreate(BaseModel):
    title: str
    category: str
    description: Optional[str] = None
    amount: Optional[float] = 0.0

class RecordUpdate(BaseModel):
    title: Optional[str] = None
    category: Optional[str] = None
    description: Optional[str] = None
    amount: Optional[float] = None

class RecordResponse(BaseModel):
    id: int
    title: str
    category: str
    description: Optional[str] = None
    amount: float
    created_at: datetime
    owner_id: int

    model_config = ConfigDict(from_attributes=True)
