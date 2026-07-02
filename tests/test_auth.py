import pytest
import allure
import requests
from utils.config import API_BASE_URL


@allure.feature("Authentication")
class TestAuth:

    @allure.story("Valid Authentication")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.smoke
    @pytest.mark.auth
    def test_auth_with_valid_credentials(self, api_client):
        token = api_client.authenticate()
        assert token is not None
        assert len(token) > 0

    @allure.story("Invalid Authentication")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.auth
    @pytest.mark.negative
    def test_auth_with_invalid_credentials(self):
        response = requests.post(
            f"{API_BASE_URL}/auth",
            json={"username": "invalid", "password": "wrong"},
        )
        data = response.json()
        assert "token" not in data or data.get("reason") == "Bad credentials"

    @allure.story("Empty Credentials")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.auth
    @pytest.mark.negative
    def test_auth_with_empty_body(self):
        response = requests.post(
            f"{API_BASE_URL}/auth",
            json={},
        )
        data = response.json()
        assert "token" not in data
