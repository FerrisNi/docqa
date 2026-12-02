"""Shared test fixtures.

Tests run against an in-memory SQLite database, so they are fast and need
no Docker. The real app uses Postgres; we swap the DB by overriding the
get_db dependency. This is the main reason FastAPI uses Depends().
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app import models  # noqa: F401
from app.database import Base, get_db
from app.main import app


@pytest.fixture()
def client():
    # StaticPool keeps one shared connection so the in-memory DB survives
    # across the multiple sessions a test creates.
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    TestingSession = sessionmaker(bind=engine, autoflush=False)

    def override_get_db():
        db = TestingSession()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()  # undo the override so tests stay isolated
    Base.metadata.drop_all(engine)
