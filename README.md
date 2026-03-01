Employee CRUD Async

This project provides an async FastAPI application with CRUD endpoints for an Employee entity using PostgreSQL.

Quickstart:
1. Copy .env.example to .env and set DATABASE_URL
2. Install dependencies with Poetry: poetry install
3. Run: poetry run uvicorn app.main:app --reload

Endpoints:
- POST /employees/
- GET /employees/
- GET /employees/{id}
- PUT /employees/{id}
- DELETE /employees/{id}
