import pytest

from app.main import create_app


@pytest.fixture
def app(tmp_path):
    application = create_app({
        "TESTING": True,
        "DATABASE": tmp_path / "test.db",
        "SECRET_KEY": "test-only-secret",
    })
    return application


@pytest.fixture
def client(app):
    return app.test_client()
