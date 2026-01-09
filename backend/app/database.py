"""
Database Configuration
Similar to: TypeORM configuration in NestJS or database.module.ts
"""

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

# SQLite database URL (file-based)
DATABASE_URL = "sqlite+aiosqlite:///./tasks.db"

# Create async engine (similar to TypeORM DataSource)
engine = create_async_engine(
    DATABASE_URL,
    echo=True,  # Logs SQL queries (like TypeORM logging)
)

# Session factory (similar to getting a repository in NestJS)
AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

# Base class for models (similar to TypeORM Entity decorator base)
Base = declarative_base()


# Dependency Injection: Get database session
# Similar to: @InjectRepository() in NestJS
async def get_db():
    """
    Dependency that provides a database session.
    FastAPI will automatically close this after the request.
    Like NestJS's DI system with request-scoped providers.
    """
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()
