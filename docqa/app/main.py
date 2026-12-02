"""Application entry point: builds the FastAPI app and wires everything in."""
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app import models  # noqa: F401  (importing registers the tables on Base)
from app.database import Base, engine
from app.routers import documents, health, users


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    # Runs once at startup. create_all makes any missing tables.
    # Later we will replace this with Alembic migrations.
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="DocQA", version="0.1.0", lifespan=lifespan)

app.include_router(health.router)
app.include_router(users.router)
app.include_router(documents.router)
