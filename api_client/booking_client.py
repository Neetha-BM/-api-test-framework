import requests
from utils.config import API_BASE_URL, AUTH_USERNAME, AUTH_PASSWORD


class BookingClient:
    def __init__(self, base_url: str = API_BASE_URL):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json",
        })
        self.token = None

    def authenticate(self) -> str:
        response = self.session.post(
            f"{self.base_url}/auth",
            json={"username": AUTH_USERNAME, "password": AUTH_PASSWORD},
        )
        response.raise_for_status()
        self.token = response.json()["token"]
        self.session.cookies.set("token", self.token)
        return self.token

    def get_booking_ids(self, params: dict = None) -> requests.Response:
        return self.session.get(f"{self.base_url}/booking", params=params)

    def get_booking(self, booking_id: int) -> requests.Response:
        return self.session.get(f"{self.base_url}/booking/{booking_id}")

    def create_booking(self, payload: dict) -> requests.Response:
        return self.session.post(f"{self.base_url}/booking", json=payload)

    def update_booking(self, booking_id: int, payload: dict) -> requests.Response:
        return self.session.put(
            f"{self.base_url}/booking/{booking_id}", json=payload
        )

    def partial_update_booking(self, booking_id: int, payload: dict) -> requests.Response:
        return self.session.patch(
            f"{self.base_url}/booking/{booking_id}", json=payload
        )

    def delete_booking(self, booking_id: int) -> requests.Response:
        return self.session.delete(f"{self.base_url}/booking/{booking_id}")

    def health_check(self) -> requests.Response:
        return self.session.get(f"{self.base_url}/ping")
