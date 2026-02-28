from sqlalchemy.orm import Session
from ..models import Employee
from typing import List, Optional


class EmployeeRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, *, obj_in: dict) -> Employee:
        emp = Employee(**obj_in)
        self.db.add(emp)
        self.db.commit()
        self.db.refresh(emp)
        return emp

    def get(self, *, employee_id: int) -> Optional[Employee]:
        return self.db.query(Employee).filter(Employee.id == employee_id).first()

    def list(self, *, skip: int = 0, limit: int = 100) -> List[Employee]:
        return self.db.query(Employee).offset(skip).limit(limit).all()

    def update(self, *, employee: Employee, obj_in: dict) -> Employee:
        for field, value in obj_in.items():
            if hasattr(employee, field) and value is not None:
                setattr(employee, field, value)
        self.db.add(employee)
        self.db.commit()
        self.db.refresh(employee)
        return employee

    def delete(self, *, employee: Employee) -> None:
        self.db.delete(employee)
        self.db.commit()
