from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional
from app.repositories.employee_repository import EmployeeRepository
from app.schemas.employee_schema import EmployeeCreate, EmployeeUpdate
from app.models.employee_model import Employee


class EmployeeService:
    def __init__(self, session: AsyncSession):
        self.repo = EmployeeRepository(session)

    async def create_employee(self, payload: EmployeeCreate) -> Employee:
        return await self.repo.create(payload)

    async def get_employee(self, emp_id: int) -> Optional[Employee]:
        return await self.repo.get(emp_id)

    async def list_employees(self, limit: int = 100, offset: int = 0) -> List[Employee]:
        return await self.repo.list(limit=limit, offset=offset)

    async def update_employee(self, emp_id: int, payload: EmployeeUpdate) -> Optional[Employee]:
        return await self.repo.update(emp_id, payload)

    async def delete_employee(self, emp_id: int) -> bool:
        return await self.repo.delete(emp_id)
