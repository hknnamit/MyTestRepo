Plan

1. Project scaffolding
   - Create a Poetry pyproject.toml with dependencies: fastapi, uvicorn, sqlalchemy, psycopg2-binary, pydantic, python-dotenv (optional).
   - Create package layout under initial_setup/app with controllers, services, repositories.

2. Configuration and DB
   - Implement config.py to read DATABASE_URL from environment.
   - Implement db.py to create SQLAlchemy engine and sessionmaker.

3. Models and Schemas
   - Implement models.py with Employee SQLAlchemy model.
   - Implement schemas.py with Pydantic models for EmployeeCreate, EmployeeUpdate, EmployeeRead.

4. Repository, Service, Controller
   - Implement EmployeeRepository with CRUD DB access.
   - Implement EmployeeService that uses repository for business logic and validation.
   - Implement EmployeeController (FastAPI router) exposing the endpoints.
   - Wire the router in main.py and include startup events to test DB connection.

5. Documentation and helper files
   - Create README with usage and environment instructions.
   - .gitignore

6. Commit and push changes and open a PR

Notes
- Use synchronous SQLAlchemy sessions for simplicity and compatibility.
- All files placed under initial_setup folder in the repository.
