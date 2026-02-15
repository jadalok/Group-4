import pytest
from src import app, status


@pytest.fixture()
def client():
    """Flask test client"""
    return app.test_client()


def test_get_nonexistent_counter(client):
    """It should return 404 when retrieving a counter that does not exist"""
    response = client.get("/counters/does_not_exist")
    assert response.status_code == status.HTTP_404_NOT_FOUND