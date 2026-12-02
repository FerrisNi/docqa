"""Pydantic schemas: the shape of data going IN and OUT of the API.

Models (models.py) describe database rows. Schemas describe JSON.
Keeping them separate means you never accidentally expose a database
column you did not mean to, and the API can change independently of the DB.
"""
from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserCreate(BaseModel):
    email: EmailStr


class UserRead(BaseModel):
    # from_attributes lets Pydantic read values off an ORM object
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    created_at: datetime


class DocumentCreate(BaseModel):
    user_id: int
    filename: str = Field(min_length=1, max_length=255)


class DocumentRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    filename: str
    status: str
    created_at: datetime
