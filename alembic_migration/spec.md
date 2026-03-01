Feature: Add Alembic DB migrations and environment-based DATABASE_URL

Goal:
- Provide Alembic configuration so DB schema can be managed with migrations.
- Read DB connection pieces from env vars (DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME, DB_SCHEMA) and construct DATABASE_URL.
- Ensure application uses asyncpg driver at runtime while Alembic uses psycopg2-compatible DATABASE_URL for migrations.

Acceptance criteria:
- app/db.py builds DATABASE_URL from env vars when DATABASE_URL is not provided.
- app uses an async SQLAlchemy engine (asyncpg) at runtime.
- alembic/ directory and alembic.ini exist and can read DATABASE_URL from environment.
- .env.example documents required env variables.
