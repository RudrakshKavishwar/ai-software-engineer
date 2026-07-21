from dataclasses import dataclass
from os import getenv
from typing import Optional


@dataclass
class Settings:
    PROJECT_NAME: str = "rudra"
    DESCRIPTION: str = "Simple hotel management app"
    VERSION: str = "0.1.0"
    API_PREFIX: str = "/api"

    POSTGRES_SERVER: str = getenv("POSTGRES_SERVER", "localhost")
    POSTGRES_PORT: str = getenv("POSTGRES_PORT", "5432")
    POSTGRES_USER: str = getenv("POSTGRES_USER", "postgres")
    POSTGRES_PASSWORD: str = getenv("POSTGRES_PASSWORD", "postgres")
    POSTGRES_DB: str = getenv("POSTGRES_DB", "rudra_db")

    DATABASE_URL: Optional[str] = None

    def __post_init__(self):
        self.DATABASE_URL = (
            f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@"
            f"{self.POSTGRES_SERVER}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
        )


settings = Settings()