Plan

1. Create project scaffolding and Poetry pyproject.toml with required dependencies.
2. Create database module (db.py) to provide async engine and session factory; read DATABASE_URL from env.
3. Implement SQLAlchemy async Employee model.
4. Implement Pydantic schemas for request/response validation.
5. Implement repository layer with async DB operations (create, get, list, update, delete).
6. Implement service layer that uses repository methods and provides business logic.
7. Implement controller (FastAPI router) exposing the CRUD endpoints.
8. Create main application entrypoint to start FastAPI app and include router.
9. Add .env.example and README with usage instructions.
10. Write tasks.md enumerating tasks and then implement all tasks.
11. Run basic sanity checks (linting/format not enforced here) and commit changes, push branch, and open PR.
