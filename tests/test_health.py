import pytest
import allure
from utils.config import RESPONSE_TIME_THRESHOLD_MS


@allure.feature("Health Check")
class TestHealthCheck:

    @allure.story("API Ping")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.smoke
    def test_health_check_returns_201(self, api_client):
        response = api_client.health_check()
        assert response.status_code == 201

    @allure.story("Response Time")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.smoke
    def test_health_check_response_time(self, api_client):
        response = api_client.health_check()
        elapsed_ms = response.elapsed.total_seconds() * 1000
        assert elapsed_ms < RESPONSE_TIME_THRESHOLD_MS, (
            f"Response took {elapsed_ms:.0f}ms, threshold is {RESPONSE_TIME_THRESHOLD_MS}ms"
        )
