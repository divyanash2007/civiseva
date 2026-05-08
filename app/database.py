from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import declarative_base
from core.config import settings

engine = None
SessionLocal = None

if settings.DATABASE_URL:
    # Auto-fix the URL prefix so asyncpg is always used,
    # regardless of what format Supabase/Railway provides.
    db_url = settings.DATABASE_URL
    if db_url.startswith("postgres://"):
        db_url = db_url.replace("postgres://", "postgresql+asyncpg://", 1)
    elif db_url.startswith("postgresql://"):
        db_url = db_url.replace("postgresql://", "postgresql+asyncpg://", 1)

    engine = create_async_engine(
        db_url,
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
