"""Database connection setup.

Three things live here:
  engine       - the connection pool to Postgres
  SessionLocal - a factory that makes a Session (one "conversation" with the DB)
  get_db       - a FastAPI dependency that gives each request its own Session
                 and always closes it afterwards
"""
from collections.abc import Iterator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.config import settings

# create_engine is lazy: it does not connect until the first query.
engine = create_engine(settings.database_url)
SessionLocal = sessionmaker(bind=engine, autoflush=False)


class Base(DeclarativeBase):
    """All ORM models inherit from this so SQLAlchemy can track their tables."""


def get_db() -> Iterator[Session]:
    db = SessionLocal()
    try:
        yield db  # the route handler runs here
    finally:
        db.close()  # runs after the response, even if an error occurred
