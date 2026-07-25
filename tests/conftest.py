import os

# Point at an isolated test database and secret BEFORE the app modules load,
# so we never touch the real dev DB (test.db) or need a real .env file in CI.
os.environ.setdefault("SECRET_KEY", "test-secret-key-for-ci")
os.environ["DATABASE_URL"] = "sqlite:///./test_ci.db"

import pytest
from fastapi.testclient import TestClient

from database import Base, engine
from main import app

@pytest.fixture(scope="session", autouse=True)
def _setup_test_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)
    engine.dispose()  # release the SQLite file handle (required on Windows before deleting it)
    try:
        if os.path.exists("test_ci.db"):
            os.remove("test_ci.db")
    except OSError:
        pass  # cleanup is best-effort; a leftover test DB file isn't fatal


@pytest.fixture()
def client():
    return TestClient(app)
