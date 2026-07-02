import pytest
import allure
import requests
from utils.config import API_BASE_URL


@allure.feature("Negative Tests")
class TestNegativeScenarios:

    @allure.story("Get Non-existent Booking")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.negative
    def test_get_nonexistent_booking(self, api_client):
        response = api_client.get_booking(999999999)
        assert response.status_code == 404

    @allure.story("Update Without Auth")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.negative
    @pytest.mark.auth
    def test_update_without_auth_returns_forbidden(self, api_client, booking_payload):
        create_response = api_client.create_booking(booking_payload)
        booking_id = create_response.json()["bookingid"]

        unauthenticated = requests.Session()
        unauthenticated.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json",
        })
        response = unauthenticated.put(
            f"{API_BASE_URL}/booking/{booking_id}",
            json=booking_payload,
        )
        assert response.status_code == 403

    @allure.story("Delete Without Auth")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.negative
    @pytest.mark.auth
    def test_delete_without_auth_returns_forbidden(self, api_client, booking_payload):
        create_response = api_client.create_booking(booking_payload)
        booking_id = create_response.json()["bookingid"]

        unauthenticated = requests.Session()
        response = unauthenticated.delete(
            f"{API_BASE_URL}/booking/{booking_id}",
        )
        assert response.status_code == 403

    @allure.story("Filter by Name")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    def test_filter_bookings_by_name(self, api_client, booking_payload):
        api_client.create_booking(booking_payload)
        response = api_client.get_booking_ids(
            params={"firstname": booking_payload["firstname"]}
        )
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
