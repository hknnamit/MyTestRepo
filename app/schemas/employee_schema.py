from typing import Optional
from pydantic import BaseModel, EmailStr
from datetime import datetime


class EmployeeCreate(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    age: Optional[int] = None
    position: Optional[str] = None


class EmployeeUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[EmailStr] = None
    age: Optional[int] = None
    position: Optional[str] = None


class EmployeeOut(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: EmailStr
    age: Optional[int] = None
    position: Optional[str] = None
    create_dt: datetime
    modify_dt: datetime

    class Config:
        orm_mode = True
