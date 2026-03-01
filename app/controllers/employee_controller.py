from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import get_session
from app.services.employee_service import EmployeeService
from app.schemas.employee_schema import EmployeeCreate, EmployeeOut, EmployeeUpdate

router = APIRouter(prefix="/employees", tags=["employees"])


@router.post("/", response_model=EmployeeOut, status_code=status.HTTP_201_CREATED)
async def create_employee(payload: EmployeeCreate, session: AsyncSession = Depends(get_session)):
    service = EmployeeService(session)
    emp = await service.create_employee(payload)
    return emp


@router.get("/", response_model=List[EmployeeOut])
async def list_employees(limit: int = 100, offset: int = 0, session: AsyncSession = Depends(get_session)):
    service = EmployeeService(session)
    return await service.list_employees(limit=limit, offset=offset)


@router.get("/{emp_id}", response_model=EmployeeOut)
async def get_employee(emp_id: int, session: AsyncSession = Depends(get_session)):
    service = EmployeeService(session)
    emp = await service.get_employee(emp_id)
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    return emp


@router.put("/{emp_id}", response_model=EmployeeOut)
async def update_employee(emp_id: int, payload: EmployeeUpdate, session: AsyncSession = Depends(get_session)):
    service = EmployeeService(session)
    emp = await service.update_employee(emp_id, payload)
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    return emp


@router.delete("/{emp_id}")
async def delete_employee(emp_id: int, session: AsyncSession = Depends(get_session)):
    service = EmployeeService(session)
    ok = await service.delete_employee(emp_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Employee not found")
    return {"ok": True}
