from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field


class BaseUser(BaseModel):
    username: str
    first_name: str | None = None
    last_name: str | None = None
    email: EmailStr
    is_active: bool | None = True

class UserInDb(BaseUser):
    user_id: int
    hashed_password: str
    created_at: datetime | None = None
    updated_at: datetime | None = None

class NewUser(BaseUser):
    password: str

class UserUpdate(BaseModel):
    password: Optional[str] = None
    fist_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[EmailStr] = None
    is_active: Optional[bool] = None

class UserOut(BaseModel):
    id: int
    username: str
    first_name: str | None = None
    last_name: str | None = None
    is_active: bool | None = True

    class Config:
        from_attributes = True
