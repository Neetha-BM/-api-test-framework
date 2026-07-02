import json
import pytest
import threading
import time
from pathlib import Path
from api_client import BookingClient
from utils.config import API_BASE_URL, MOCK_API_URL

TEST_DATA_DIR = Path(__file__).parent.parent / "test_data"
SCHEMA_DIR = Path(__file__).parent.parent / "schemas"


@pytest.fixture(scope="session")
def api_client():
    client = BookingClient(base_url=API_BASE_URL)
    return client


@pytest.fixture(scope="session")
def authenticated_client():
    client = BookingClient(base_url=API_BASE_URL)
    client.authenticate()
    return client


@pytest.fixture
def booking_payload():
    with open(TEST_DATA_DIR / "bookings.json") as f:
        data = json.load(f)
    return data["valid_booking"]


@pytest.fixture
def updated_booking_payload():
    with open(TEST_DATA_DIR / "bookings.json") as f:
        data = json.load(f)
    return data["updated_booking"]


@pytest.fixture
def partial_update_payload():
    with open(TEST_DATA_DIR / "bookings.json") as f:
        data = json.load(f)
    return data["partial_update"]


@pytest.fixture
def invalid_bookings():
    with open(TEST_DATA_DIR / "bookings.json") as f:
        data = json.load(f)
    return data["invalid_bookings"]


def load_schema(schema_name: str) -> dict:
    with open(SCHEMA_DIR / schema_name) as f:
        return json.load(f)


@pytest.fixture(scope="session")
def mock_server():
    import sys
    sys.path.insert(0, str(Path(__file__).parent.parent / "mock_api"))
    from app import app

    app.config["TESTING"] = True
    server = threading.Thread(
        target=lambda: app.run(port=5000, use_reloader=False),
        daemon=True,
    )
    server.start()
    time.sleep(1)
    yield MOCK_API_URL


@pytest.fixture
def mock_client(mock_server):
    client = BookingClient(base_url=mock_server)
    return client


@pytest.fixture
def authenticated_mock_client(mock_server):
    client = BookingClient(base_url=mock_server)
    client.authenticate()
    return client
