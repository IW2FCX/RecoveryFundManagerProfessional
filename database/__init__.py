from __future__ import annotations

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


DATABASE_URL = "sqlite:///./database/recovery_fund_manager.sqlite3"
engine = create_engine(DATABASE_URL, echo=False)


def init_db() -> None:
    Base.metadata.create_all(engine)
