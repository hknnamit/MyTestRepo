from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional
from app.repositories.department_repository import DepartmentRepository
from app.schemas.department_schema import DepartmentCreate, DepartmentUpdate
from app.models.department_model import Department


class DepartmentService:
    def __init__(self, session: AsyncSession):
        self.repo = DepartmentRepository(session)

    async def create_department(self, payload: DepartmentCreate) -> Department:
        return await self.repo.create(payload)

    async def get_department(self, dept_id: int) -> Optional[Department]:
        return await self.repo.get(dept_id)

    async def list_departments(self, limit: int = 100, offset: int = 0) -> List[Department]:
        return await self.repo.list(limit=limit, offset=offset)

    async def update_department(self, dept_id: int, payload: DepartmentUpdate) -> Optional[Department]:
        return await self.repo.update(dept_id, payload)

    async def delete_department(self, dept_id: int) -> bool:
        return await self.repo.delete(dept_id)
