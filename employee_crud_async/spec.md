Feature: Employee CRUD API (async)

Goal:
- Provide a FastAPI-based asynchronous REST API to perform CRUD operations for an Employee entity backed by PostgreSQL.

Requirements:
- Use FastAPI (async) and SQLAlchemy async engine with asyncpg driver.
- Project managed by Poetry (pyproject.toml) with all required dependencies.
- Use layered architecture: controller (routers), service (business logic), repository (DB access).
- Store all files under the repository root (target_path returned by clone_repository).
- Database connection configured through DATABASE_URL environment variable; provide .env.example.
- Implement endpoints:
  - POST /employees/ : create employee
  - GET /employees/ : list employees
  - GET /employees/{id} : get employee by id
  - PUT /employees/{id} : update employee
  - DELETE /employees/{id} : delete employee

Data model (Employee):
- id: integer (primary key)
- first_name: string
- last_name: string
- email: string (unique)
- age: integer (optional)
- position: string (optional)
- created_at: datetime (auto)

Non-functional:
- Async implementation (async SQLAlchemy + asyncpg)
- Clear separation of concerns (controller/service/repository)
- Minimal examples and .env.example
