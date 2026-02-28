Specification: Employee CRUD FastAPI service

Overview
- Implement a FastAPI application providing CRUD operations for an Employee entity.
- Use PostgreSQL as the persistence layer, with the connection provided via environment variable DATABASE_URL.
- Use a layered architecture: controller (HTTP routes), service (business logic), repository (DB interactions).
- Use SQLAlchemy for ORM and Pydantic for request/response schemas.
- Package the project as a Poetry project (pyproject.toml) listing required dependencies.

Requirements
- Endpoints:
  - POST /employees: create an employee
  - GET /employees: list employees (with optional pagination)
  - GET /employees/{id}: get employee by id
  - PUT /employees/{id}: update employee
  - DELETE /employees/{id}: delete employee
- Employee model fields:
  - id: int (primary key, autoincrement)
  - first_name: string
  - last_name: string
  - email: string (unique)
  - department: string | nullable
  - salary: float | nullable
  - created_at: timestamp
- Configuration through environment (DATABASE_URL). The app must fail loudly if DB URL is missing.
- Clear README with run instructions.

Non-functional
- Simple, readable code with separation of concerns.
- Minimal external tools: no docker-compose included (user requested use environment connections).
- Tests are out of scope for initial implementation but code should be testable.
