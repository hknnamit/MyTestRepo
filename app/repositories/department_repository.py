from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.department_model import Department, employee_department_mapping
from app.schemas.department_schema import DepartmentCreate, DepartmentUpdate
from app.models.employee_model import Employee


class DepartmentRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, payload: DepartmentCreate) -> Department:
        dept = Department(name=payload.name)
        self.session.add(dept)
        await self.session.flush()
        if payload.employee_ids:
            # attach employees
            q = select(Employee).where(Employee.id.in_(payload.employee_ids))
            result = await self.session.execute(q)
            employees = result.scalars().all()
            for e in employees:
                dept.employees.append(e)
            self.session.add(dept)
            await self.session.flush()
        await self.session.refresh(dept)
        return dept

    async def get(self, dept_id: int) -> Optional[Department]:
        q = select(Department).where(Department.id == dept_id)
        result = await self.session.execute(q)
        return result.scalars().first()

    async def list(self, limit: int = 100, offset: int = 0) -> List[Department]:
        q = select(Department).limit(limit).offset(offset)
        result = await self.session.execute(q)
        return result.scalars().all()

    async def update(self, dept_id: int, payload: DepartmentUpdate) -> Optional[Department]:
        q = select(Department).where(Department.id == dept_id)
        result = await self.session.execute(q)
        dept = result.scalars().first()
        if not dept:
            return None
        if payload.name is not None:
            dept.name = payload.name
        if payload.employee_ids is not None:
            # reset employees
            dept.employees = []
            if payload.employee_ids:
                q = select(Employee).where(Employee.id.in_(payload.employee_ids))
                res = await self.session.execute(q)
                employees = res.scalars().all()
                for e in employees:
                    dept.employees.append(e)
        self.session.add(dept)
        await self.session.flush()
        await self.session.refresh(dept)
        return dept

    async def delete(self, dept_id: int) -> bool:
        q = select(Department).where(Department.id == dept_id)
        result = await self.session.execute(q)
        dept = result.scalars().first()
        if not dept:
            return False
        await self.session.delete(dept)
        await self.session.flush()
        return True
