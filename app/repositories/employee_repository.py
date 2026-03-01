from typing import List, Optional
from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.employee_model import Employee
from app.schemas.employee_schema import EmployeeCreate, EmployeeUpdate


class EmployeeRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, payload: EmployeeCreate) -> Employee:
        emp = Employee(**payload.dict())
        self.session.add(emp)
        await self.session.flush()
        await self.session.refresh(emp)
        return emp

    async def get(self, emp_id: int) -> Optional[Employee]:
        q = select(Employee).where(Employee.id == emp_id)
        result = await self.session.execute(q)
        return result.scalars().first()

    async def list(self, limit: int = 100, offset: int = 0) -> List[Employee]:
        q = select(Employee).limit(limit).offset(offset)
        result = await self.session.execute(q)
        return result.scalars().all()

    async def update(self, emp_id: int, payload: EmployeeUpdate) -> Optional[Employee]:
        q = select(Employee).where(Employee.id == emp_id)
        result = await self.session.execute(q)
        emp = result.scalars().first()
        if not emp:
            return None
        for k, v in payload.dict(exclude_unset=True).items():
            setattr(emp, k, v)
        self.session.add(emp)
        await self.session.flush()
        await self.session.refresh(emp)
        return emp

    async def delete(self, emp_id: int) -> bool:
        q = select(Employee).where(Employee.id == emp_id)
        result = await self.session.execute(q)
        emp = result.scalars().first()
        if not emp:
            return False
        await self.session.delete(emp)
        await self.session.flush()
        return True
