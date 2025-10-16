'''User Model'''
from typing import List
from sqlmodel import Field, Relationship
from .base import BaseModel

class User(BaseModel, table = True):
    __tablename__ = "users"
    username: str = Field(unique=True, nullable=False, index=True)
    hashed_password: str = Field(nullable=False)
    email: str = Field(unique=True, index=True)
    first_name: str | None = Field(nullable=False)
    last_name: str | None = Field(default=None)
    is_active: bool | None = Field(default=True)

    # Relationships
    # practicesessions: List["PracticeSession"] = Relationship(back_populates="user")
    # user_rights: List["UserRight"] = Relationship(back_populates="user")

    class Config:
        arbitrary_types_allowed = True
