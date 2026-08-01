from __future__ import annotations

from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session


class Base(DeclarativeBase):
    """Base class for all database models."""


DB_DIR = Path(__file__).resolve().parent.parent / "database"
DB_PATH = DB_DIR / "recovery_fund_manager.sqlite3"
DB_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(DB_URL, echo=False, future=True)


def init_db() -> None:
    """Create the SQLite database and all tables if they do not exist."""
    DB_DIR.mkdir(parents=True, exist_ok=True)
    Base.metadata.create_all(bind=engine)


def get_session() -> Session:
    """Return a new SQLAlchemy session."""
    return Session(bind=engine)
