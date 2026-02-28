from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


class EmployeeBase(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    department: Optional[str] = None
    salary: Optional[float] = None


class EmployeeCreate(EmployeeBase):
    pass


class EmployeeUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[EmailStr] = None
    department: Optional[str] = None
    salary: Optional[float] = None


class EmployeeRead(EmployeeBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True
