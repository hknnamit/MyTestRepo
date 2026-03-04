from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import get_session
from app.services.department_service import DepartmentService
from app.schemas.department_schema import DepartmentCreate, DepartmentOut, DepartmentUpdate

router = APIRouter(prefix="/departments", tags=["departments"])


@router.post("/", response_model=DepartmentOut, status_code=status.HTTP_201_CREATED)
async def create_department(payload: DepartmentCreate, session: AsyncSession = Depends(get_session)):
    service = DepartmentService(session)
    dept = await service.create_department(payload)
    return dept


@router.get("/", response_model=List[DepartmentOut])
async def list_departments(limit: int = 100, offset: int = 0, session: AsyncSession = Depends(get_session)):
    service = DepartmentService(session)
    return await service.list_departments(limit=limit, offset=offset)


@router.get("/{dept_id}", response_model=DepartmentOut)
async def get_department(dept_id: int, session: AsyncSession = Depends(get_session)):
    service = DepartmentService(session)
    dept = await service.get_department(dept_id)
    if not dept:
        raise HTTPException(status_code=404, detail="Department not found")
    return dept


@router.put("/{dept_id}", response_model=DepartmentOut)
async def update_department(dept_id: int, payload: DepartmentUpdate, session: AsyncSession = Depends(get_session)):
    service = DepartmentService(session)
    dept = await service.update_department(dept_id, payload)
    if not dept:
        raise HTTPException(status_code=404, detail="Department not found")
    return dept


@router.delete("/{dept_id}")
async def delete_department(dept_id: int, session: AsyncSession = Depends(get_session)):
    service = DepartmentService(session)
    ok = await service.delete_department(dept_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Department not found")
    return {"ok": True}
