from sqlmodel import create_engine, Session
from typing import Generator
from contextlib import contextmanager

from .config import settings

# Create the database engine with connection pooling
engine = create_engine(
    settings.DATABASE_URL,
    # Connection pool settings
    pool_size=20,  # Number of connection objects to maintain in the pool
    max_overflow=30,  # Number of connections that can be created beyond pool_size
    pool_pre_ping=True,  # Verify connections before using them
    pool_recycle=3600,  # Recycle connections after 1 hour
)


def get_session() -> Generator[Session, None, None]:
    """Get a database session."""
    with Session(engine) as session:
        yield session