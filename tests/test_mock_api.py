import pytest
import allure


@allure.feature("Mock API")
class TestMockAPI:

    @allure.story("Health Check")
    @pytest.mark.mock
    def test_mock_health_check(self, mock_client):
        response = mock_client.health_check()
        assert response.status_code == 201

    @allure.story("Authentication")
    @pytest.mark.mock
    def test_mock_auth(self, mock_client):
        token = mock_client.authenticate()
        assert token == "mock_token_abc123"

    @allure.story("Create and Get Booking")
    @pytest.mark.mock
    def test_mock_create_and_get_booking(self, mock_client, booking_payload):
        create_response = mock_client.create_booking(booking_payload)
        assert create_response.status_code == 200
        booking_id = create_response.json()["bookingid"]

        get_response = mock_client.get_booking(booking_id)
        assert get_response.status_code == 200
        assert get_response.json()["firstname"] == booking_payload["firstname"]

    @allure.story("Update Booking")
    @pytest.mark.mock
    def test_mock_update_booking(self, authenticated_mock_client, booking_payload, updated_booking_payload):
        create_response = authenticated_mock_client.create_booking(booking_payload)
        booking_id = create_response.json()["bookingid"]

        update_response = authenticated_mock_client.update_booking(booking_id, updated_booking_payload)
        assert update_response.status_code == 200
        assert update_response.json()["firstname"] == updated_booking_payload["firstname"]

    @allure.story("Delete Booking")
    @pytest.mark.mock
    def test_mock_delete_booking(self, authenticated_mock_client, booking_payload):
        create_response = authenticated_mock_client.create_booking(booking_payload)
        booking_id = create_response.json()["bookingid"]

        delete_response = authenticated_mock_client.delete_booking(booking_id)
        assert delete_response.status_code == 201

        get_response = authenticated_mock_client.get_booking(booking_id)
        assert get_response.status_code == 404

    @allure.story("Unauthorized Update")
    @pytest.mark.mock
    @pytest.mark.negative
    def test_mock_update_without_auth_forbidden(self, mock_client, booking_payload):
        create_response = mock_client.create_booking(booking_payload)
        booking_id = create_response.json()["bookingid"]

        update_response = mock_client.update_booking(booking_id, booking_payload)
        assert update_response.status_code == 403
