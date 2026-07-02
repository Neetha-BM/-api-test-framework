import pytest
import allure
import jsonschema
from tests.conftest import load_schema
from utils.config import RESPONSE_TIME_THRESHOLD_MS


@allure.feature("Booking CRUD")
class TestBookingCRUD:

    @allure.story("Create Booking")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.smoke
    @pytest.mark.crud
    def test_create_booking(self, api_client, booking_payload):
        response = api_client.create_booking(booking_payload)
        assert response.status_code == 200
        data = response.json()
        assert "bookingid" in data
        assert data["booking"]["firstname"] == booking_payload["firstname"]
        assert data["booking"]["lastname"] == booking_payload["lastname"]

    @allure.story("Create Booking Schema Validation")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.schema
    @pytest.mark.crud
    def test_create_booking_response_matches_schema(self, api_client, booking_payload):
        response = api_client.create_booking(booking_payload)
        schema = load_schema("create_booking_response_schema.json")
        jsonschema.validate(instance=response.json(), schema=schema)

    @allure.story("Get Booking")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.smoke
    @pytest.mark.crud
    def test_get_booking_by_id(self, api_client, booking_payload):
        create_response = api_client.create_booking(booking_payload)
        booking_id = create_response.json()["bookingid"]

        response = api_client.get_booking(booking_id)
        assert response.status_code == 200
        data = response.json()
        assert data["firstname"] == booking_payload["firstname"]

    @allure.story("Get Booking Schema Validation")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.schema
    @pytest.mark.crud
    def test_get_booking_response_matches_schema(self, api_client, booking_payload):
        create_response = api_client.create_booking(booking_payload)
        booking_id = create_response.json()["bookingid"]

        response = api_client.get_booking(booking_id)
        schema = load_schema("booking_schema.json")
        jsonschema.validate(instance=response.json(), schema=schema)

    @allure.story("List Bookings")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    @pytest.mark.crud
    def test_list_booking_ids(self, api_client):
        response = api_client.get_booking_ids()
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        if len(data) > 0:
            assert "bookingid" in data[0]

    @allure.story("Update Booking")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.crud
    def test_update_booking(self, authenticated_client, booking_payload, updated_booking_payload):
        create_response = authenticated_client.create_booking(booking_payload)
        booking_id = create_response.json()["bookingid"]

        response = authenticated_client.update_booking(booking_id, updated_booking_payload)
        assert response.status_code == 200
        data = response.json()
        assert data["firstname"] == updated_booking_payload["firstname"]
        assert data["lastname"] == updated_booking_payload["lastname"]
        assert data["totalprice"] == updated_booking_payload["totalprice"]

    @allure.story("Partial Update Booking")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.crud
    def test_partial_update_booking(self, authenticated_client, booking_payload, partial_update_payload):
        create_response = authenticated_client.create_booking(booking_payload)
        booking_id = create_response.json()["bookingid"]

        response = authenticated_client.partial_update_booking(booking_id, partial_update_payload)
        assert response.status_code == 200
        data = response.json()
        assert data["firstname"] == partial_update_payload["firstname"]
        assert data["totalprice"] == partial_update_payload["totalprice"]
        assert data["lastname"] == booking_payload["lastname"]

    @allure.story("Delete Booking")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.crud
    def test_delete_booking(self, authenticated_client, booking_payload):
        create_response = authenticated_client.create_booking(booking_payload)
        booking_id = create_response.json()["bookingid"]

        response = authenticated_client.delete_booking(booking_id)
        assert response.status_code == 201

        get_response = authenticated_client.get_booking(booking_id)
        assert get_response.status_code == 404

    @allure.story("Response Time")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    def test_create_booking_response_time(self, api_client, booking_payload):
        response = api_client.create_booking(booking_payload)
        elapsed_ms = response.elapsed.total_seconds() * 1000
        assert elapsed_ms < RESPONSE_TIME_THRESHOLD_MS, (
            f"Response took {elapsed_ms:.0f}ms, threshold is {RESPONSE_TIME_THRESHOLD_MS}ms"
        )
