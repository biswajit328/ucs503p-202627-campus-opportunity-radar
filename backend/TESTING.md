# Backend tests on Windows

Backend tests run only against a dedicated local PostgreSQL database. Pytest sets
`NEXORA_TESTING=1` before importing the application. In that mode the database
module requires `TEST_DATABASE_URL`, rejects missing values, rejects the
development database identity, requires a local host, and requires a database
name ending in `_test` or `_testing`. It never falls back to `DATABASE_URL`.

## Create the isolated database

Start the existing local PostgreSQL service (for this repository, from the
project root):

```powershell
docker compose up -d db
```

Create an empty database named `nexora_test` using a local PostgreSQL account
that has permission to create databases. Keep credentials private. For example,
use `psql` interactively and enter the command at its prompt:

```sql
CREATE DATABASE nexora_test;
```

If it already exists, do not drop or recreate it. Configure its URL in
`backend/.env` as `TEST_DATABASE_URL`, using the same local PostgreSQL host and
an authorized account. The database name must end in `_test` or `_testing`.
Never point this variable at the development database or a hosted/production
service. `backend/.env.example` shows the expected variable shape with
placeholders only.

## Initialize and run

From `backend` in PowerShell, activate the virtual environment and apply the
existing migrations to the test database. The test-mode guard makes Alembic use
`TEST_DATABASE_URL` when `NEXORA_TESTING=1` is set:

```powershell
.\venv\Scripts\Activate.ps1
$env:NEXORA_TESTING = "1"
alembic upgrade head
Remove-Item Env:NEXORA_TESTING
pytest
```

Tests share one outer database transaction per test. Application commits and
direct `SessionLocal` usage are contained in savepoints, then the outer
transaction is rolled back. Do not use pytest against the development database.

The guard is intentionally fail-closed. If `TEST_DATABASE_URL` is absent,
matches the development host/port/database, points to a non-local host, or does
not name a `_test`/`_testing` database, application import under pytest fails
before any test can connect.
