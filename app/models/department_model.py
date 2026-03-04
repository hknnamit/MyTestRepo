from sqlalchemy import Column, Integer, String, DateTime, Table, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.db import Base
from app.models.employee_model import Employee

employee_department_mapping = Table(
    "employee_department_mapping",
    Base.metadata,
    Column("employee_id", Integer, ForeignKey("employees.id", ondelete="CASCADE"), primary_key=True),
    Column("department_id", Integer, ForeignKey("departments.id", ondelete="CASCADE"), primary_key=True),
)


class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, nullable=False, index=True)
    create_dt = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    modify_dt = Column(DateTime(timezone=True), server_default=func.now(), server_onupdate=func.now(), nullable=False)

    employees = relationship("Employee", secondary=employee_department_mapping, backref="departments")
