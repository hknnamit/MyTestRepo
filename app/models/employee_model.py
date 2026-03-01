from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from app.db import Base


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, nullable=False, index=True)
    age = Column(Integer, nullable=True)
    position = Column(String(100), nullable=True)
    create_dt = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    modify_dt = Column(DateTime(timezone=True), server_default=func.now(), server_onupdate=func.now(), nullable=False)
