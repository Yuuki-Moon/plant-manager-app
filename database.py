from pathlib import Path

from sqlmodel import SQLModel, create_engine

from config import get_settings
from models.breeder import Breeder  # noqa: F401

settings = get_settings()
Path(settings["database_url"].replace("sqlite:///", "")).parent.mkdir(parents=True, exist_ok=True)

engine = create_engine(
    settings["database_url"],
    connect_args={"check_same_thread": False},
)


def create_db_and_tables() -> None:
    SQLModel.metadata.create_all(engine)