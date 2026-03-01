Plan:
1. Add Alembic configuration files (alembic.ini, alembic/env.py, script template) to the repo.
2. Update app/db.py to construct DATABASE_URL from env vars when not provided and ensure application uses asyncpg at runtime.
3. Update .env.example to document DB_* variables and example DATABASE_URL format.
4. Create spec.md, plan.md, tasks.md artifacts in feature directory.
5. Commit changes on a new branch and create a pull request.

Implementation notes:
- Alembic env.py will read DATABASE_URL from environment so users can run migrations without changing files.
- app/db.py will create a psycopg2-style DATABASE_URL for Alembic but convert to asyncpg for runtime.
