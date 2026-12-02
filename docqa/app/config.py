"""Application settings, read from environment variables.

pydantic-settings maps the env var DATABASE_URL onto the field
`database_url` automatically (case-insensitive). If the variable is not
set, the default below is used. This keeps secrets and environment-specific
values out of the code (a core "12-factor app" habit).
"""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "postgresql+psycopg://docqa:docqa@localhost:5432/docqa"


settings = Settings()
