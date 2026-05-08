from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import declarative_base
from core.config import settings

# If DATABASE_URL is not provided or empty, we will fail to connect.
# We expect the user to provide it in the .env file.
# Note: For Supabase, the asyncpg driver should be used: postgresql+asyncpg://...

engine = None
SessionLocal = None

if settings.DATABASE_URL:
    engine = create_async_engine(
        settings.DATABASE_URL, 
        echo=True,
        # Required for Supabase Connection Pooler (port 6543)
        connect_args={
            "prepared_statement_cache_size": 0,
            "statement_cache_size": 0
        }
    )
    SessionLocal = async_sessionmaker(
        engine, class_=AsyncSession, expire_on_commit=False
    )

Base = declarative_base()

async def get_db():
    if not SessionLocal:
        raise Exception("Database URL not configured")
    async with SessionLocal() as session:
        yield session
