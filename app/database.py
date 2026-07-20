from __future__ import annotations

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

import os

DATABASE_URL: str = os.environ.get("DATABASE_URL", "sqlite:///./tasks.db")

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass


def init_db() -> None:
    """Create all tables. Call once at app startup."""
    from app import models  # noqa: F401 — import triggers table registration
    Base.metadata.create_all(bind=engine)


def get_db() -> Session:
    """
    Return a database session.

    Callers are responsible for closing the session after use.
    In routes, prefer using this inside a try/finally block.
    """
    return SessionLocal()
