from typing import Optional, List
from pydantic import BaseModel
from datetime import datetime


class DepartmentCreate(BaseModel):
    name: str
    employee_ids: Optional[List[int]] = None


class DepartmentUpdate(BaseModel):
    name: Optional[str] = None
    employee_ids: Optional[List[int]] = None


class DepartmentOut(BaseModel):
    id: int
    name: str
    create_dt: datetime
    modify_dt: datetime
    employee_ids: Optional[List[int]] = None

    class Config:
        orm_mode = True
