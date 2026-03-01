import os
from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
from urllib.parse import quote_plus

load_dotenv()

# Build DATABASE_URL from individual env vars if not provided
# Expected env var names: DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME, DB_SCHEMA
_db_url = os.getenv('DATABASE_URL')
if not _db_url:
    user = os.getenv('DB_USER', 'user')
    password = os.getenv('DB_PASSWORD', 'pass')
    host = os.getenv('DB_HOST', 'localhost')
    port = os.getenv('DB_PORT', '5432')
    db = os.getenv('DB_NAME', 'dbname')
    schema = os.getenv('DB_SCHEMA', 'public')
    # options need to be URL encoded
    options = quote_plus(f"-csearch_path={schema}")
    # Use psycopg2 scheme for a canonical DATABASE_URL (useful for Alembic)
    _db_url = f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db}?options={options}"

DATABASE_URL = _db_url

# For application runtime we use asyncpg driver; convert if necessary
if DATABASE_URL.startswith('postgresql+psycopg2'):
    async_database_url = DATABASE_URL.replace('postgresql+psycopg2', 'postgresql+asyncpg', 1)
elif DATABASE_URL.startswith('postgresql://'):
    async_database_url = DATABASE_URL.replace('postgresql://', 'postgresql+asyncpg://', 1)
else:
    async_database_url = DATABASE_URL

engine = create_async_engine(async_database_url, echo=False, future=True)

AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

Base = declarative_base()

async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        yield session
