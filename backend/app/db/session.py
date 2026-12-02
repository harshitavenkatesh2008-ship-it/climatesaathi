from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import declarative_base, sessionmaker

from app.config import settings

try:
    engine = create_engine(
        settings.database_url or "sqlite:///./local.db",
        pool_pre_ping=True,
        pool_recycle=300,
    )
except (SQLAlchemyError, ValueError):
    # An invalid URL leaves sessions unbound so the health check can report an error.
    engine = None

SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


def get_db():
    with SessionLocal() as session:
        yield session
