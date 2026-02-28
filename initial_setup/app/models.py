from sqlalchemy import Column, Integer, String, Float, DateTime, func
from .db import Base


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=False, unique=True, index=True)
    department = Column(String(100), nullable=True)
    salary = Column(Float, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
