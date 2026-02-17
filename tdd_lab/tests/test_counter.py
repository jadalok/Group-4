"""
Test Cases for Counter Web Service

Create a service that can keep a track of multiple counters
- API must be RESTful - see the status.py file. Following these guidelines, you can make assumptions about
how to call the web service and assert what it should return.
- The endpoint should be called /counters
- When creating a counter, you must specify the name in the path.
- Duplicate names must return a conflict error code.
- The service must be able to update a counter by name.
- The service must be able to read the counter
"""

import pytest
from src import app
from src import status

@pytest.fixture()
def client():
    """Fixture for Flask test client"""
    return app.test_client()

@pytest.mark.usefixtures("client")
class TestCounterEndpoints:
    """Test cases for Counter API"""

    def test_create_counter(self, client):
        """It should create a counter"""
        result = client.post('/counters/foo')
        assert result.status_code == status.HTTP_201_CREATED


# ===========================
# Student 5: Test: Increment Counter
# Target Methods: increment()
# Author: Reon Ozaki
# Date: 2026-02-16
# Description: Ensure that incrementing a counter correctly updates its value.
# ===========================

def test_increment_counter(client):
    """It should increment a counter"""
    # First, create the counter
    client.post('/counters/bar')

    # Then, increment the counter
    result = client.post('/counters/bar/increment')
    assert result.status_code == status.HTTP_200_OK
    assert result.get_json() == {"bar": 1}