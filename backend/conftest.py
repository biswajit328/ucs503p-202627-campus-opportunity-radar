"""Force pytest onto a dedicated local test database before app imports."""

import os
from pathlib import Path

import pytest
from dotenv import load_dotenv
from sqlalchemy.orm import sessionmaker


BACKEND_ROOT = Path(__file__).resolve().parent
load_dotenv(BACKEND_ROOT / ".env")
os.environ["NEXORA_TESTING"] = "1"

# Import only after test mode is enabled. database.py rejects missing, remote,
# production-looking, and development database targets before creating an engine.
from app.core import database  # noqa: E402
from app.auth.dependencies import get_db  # noqa: E402
from app.main import app  # noqa: E402


def pytest_sessionstart(session):
    url = database.engine.url
    print(f"\n[db-isolation] connected target: {url.host}:{url.port}/{url.database}")


@pytest.fixture(autouse=True)
def isolate_database_transaction():
    """Give each test one outer transaction; commits become savepoints."""
    connection = database.engine.connect()
    outer_transaction = connection.begin()
    test_sessions = sessionmaker(
        bind=connection,
        autocommit=False,
        autoflush=False,
        join_transaction_mode="create_savepoint",
    )
    database.SessionLocal.configure(bind=connection, join_transaction_mode="create_savepoint")

    previous_override = app.dependency_overrides.get(get_db)

    def override_get_db():
        session = test_sessions()
        try:
            yield session
        finally:
            session.close()

    app.dependency_overrides[get_db] = override_get_db
    try:
        yield
    finally:
        if previous_override is None:
            app.dependency_overrides.pop(get_db, None)
        else:
            app.dependency_overrides[get_db] = previous_override
        try:
            outer_transaction.rollback()
        finally:
            connection.close()
            database.SessionLocal.configure(bind=database.engine, join_transaction_mode="conditional_savepoint")
