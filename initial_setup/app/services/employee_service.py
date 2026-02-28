from typing import List
from sqlalchemy.orm import Session
from ..repositories.employee_repository import EmployeeRepository
from ..models import Employee


class EmployeeService:
    def __init__(self, db: Session):
        self.repo = EmployeeRepository(db)

    def create_employee(self, *, data: dict) -> Employee:
        # Could add business validation here
        return self.repo.create(obj_in=data)

    def get_employee(self, *, employee_id: int) -> Employee:
        return self.repo.get(employee_id=employee_id)

    def list_employees(self, *, skip: int = 0, limit: int = 100) -> List[Employee]:
        return self.repo.list(skip=skip, limit=limit)

    def update_employee(self, *, employee_id: int, data: dict) -> Employee:
        emp = self.repo.get(employee_id=employee_id)
        if not emp:
            return None
        return self.repo.update(employee=emp, obj_in=data)

    def delete_employee(self, *, employee_id: int) -> bool:
        emp = self.repo.get(employee_id=employee_id)
        if not emp:
            return False
        self.repo.delete(employee=emp)
        return True
