Plan:

1. Add SQLAlchemy model for Department and association table employee_department_mapping in app/models/department_model.py.
2. Add Pydantic schemas: app/schemas/department_schema.py.
3. Add repository: app/repositories/department_repository.py mirroring EmployeeRepository.
4. Add service: app/services/department_service.py mirroring EmployeeService.
5. Add controller: app/controllers/department_controller.py mirroring employee_controller routes.
6. Register the department router in app/main.py.
7. Add alembic files:
   - alembic/env.py (minimal config referencing app.db.DATABASE_URL and target_metadata=Base.metadata)
   - alembic/versions/0001_create_departments.py migration script creating departments and mapping table.
8. Ensure imports and package structure are correct.
9. Run lint-style checks mentally (adhere to project conventions).
10. Commit and push changes and create PR.

Notes:
- Reuse patterns from employee implementation.
- The migration will use op.create_table to create departments and mapping tables. Use SQLAlchemy types matching model definitions.