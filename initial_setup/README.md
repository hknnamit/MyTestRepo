Employee Service

This folder contains a FastAPI application implementing CRUD operations for an Employee model using PostgreSQL.

Requirements
- Python 3.9+
- Poetry
- A PostgreSQL database; set DATABASE_URL environment variable (e.g., postgres://user:pass@host:5432/dbname)

Run
1. Install dependencies: poetry install
2. Set DATABASE_URL in environment (or .env)
3. Start server: poetry run uvicorn app.main:app --host 0.0.0.0 --port 8000

Endpoints
- GET /health
- POST /employees
- GET /employees
- GET /employees/{id}
- PUT /employees/{id}
- DELETE /employees/{id}

Notes
- This project creates DB tables on startup using SQLAlchemy metadata.create_all; for production use alembic migrations.
