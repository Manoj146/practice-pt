from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

# User Schemas
class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    email: EmailStr
    role: str
    created_at: datetime
    class Config:
        orm_mode = True


# URL Schemas
class URLCreate(BaseModel):
    long_url: str
    custom_alias: Optional[str] = None

class URLOut(BaseModel):
    id: int
    long_url: str
    short_code: str
    clicks: int
    class Config:
        orm_mode = True
