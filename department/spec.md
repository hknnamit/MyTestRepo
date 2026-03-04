Feature: Add Department entity and many-to-many mapping with Employee

Overview:
- Add a Department entity with attributes: id, name, create_dt, modify_dt.
- Create an employee_department_mapping association table to model a many-to-many relationship between Employee and Department.
- Add Alembic migration for creating the departments table and the mapping table.
- Add Department CRUD: controller, service, repository, and Pydantic schemas to mirror Employee patterns.

Constraints & Notes:
- Follow existing project patterns for code structure (controllers, services, repositories, schemas, models).
- Keep APIs consistent with existing Employee endpoints (similar routes and behaviors).
- Alembic migration should be included under alembic/ and not executed here; it provides migration scripts to create the new tables.
- Tables should be created by SQLAlchemy models (Base.metadata.create_all) as well as via alembic migrations.

Acceptance Criteria:
- app/models/department_model.py defines Department and employee_department_mapping.
- app/schemas/department_schema.py contains DepartmentCreate, DepartmentUpdate, DepartmentOut.
- app/repositories/department_repository.py implements create/get/list/update/delete methods.
- app/services/department_service.py exposes methods used by controller.
- app/controllers/department_controller.py exposes REST endpoints (/departments similar to /employees).
- app/main.py includes the department router.
- alembic/ contains env.py and a migration in alembic/versions/0001_create_departments.py creating tables.
- All new files are committed and a PR is created on branch feature/add-department-entity.