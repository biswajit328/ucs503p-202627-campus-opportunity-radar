import os
from urllib.parse import urlsplit

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

load_dotenv()

TESTING = os.getenv("NEXORA_TESTING") == "1"


def _normalize_database_url(url: str | None) -> str | None:
    if not url:
        return None
    if url.startswith("postgres://"):
        return url.replace("postgres://", "postgresql+psycopg://", 1)
    if url.startswith("postgresql://"):
        return url.replace("postgresql://", "postgresql+psycopg://", 1)
    return url


def _database_identity(url: str) -> tuple[str, int, str]:
    parsed = urlsplit(_normalize_database_url(url) or "")
    host = (parsed.hostname or "").lower()
    if host in {"localhost", "127.0.0.1", "::1"}:
        host = "local"
    return (host, parsed.port or 5432, parsed.path.lstrip("/").lower())


def _test_database_url() -> str:
    test_url = _normalize_database_url(os.getenv("TEST_DATABASE_URL"))
    if not test_url:
        raise RuntimeError("NEXORA_TESTING=1 requires TEST_DATABASE_URL; refusing to fall back to DATABASE_URL")

    development_url = _normalize_database_url(os.getenv("DATABASE_URL"))
    if development_url and _database_identity(test_url) == _database_identity(development_url):
        raise RuntimeError("TEST_DATABASE_URL points to the development database; refusing to run tests")

    parsed = urlsplit(test_url)
    host = (parsed.hostname or "").lower()
    database_name = parsed.path.lstrip("/").lower()
    if host not in {"localhost", "127.0.0.1", "::1"}:
        raise RuntimeError("TEST_DATABASE_URL must use a local test database; production/remote hosts are rejected")
    if not database_name.endswith(("_test", "_testing")):
        raise RuntimeError("TEST_DATABASE_URL database name must end in _test or _testing")
    return test_url


if TESTING:
    DATABASE_URL = _test_database_url()
else:
    DATABASE_URL = _normalize_database_url(os.getenv("DATABASE_URL"))

engine = create_engine(DATABASE_URL, connect_args={"prepare_threshold": None})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
