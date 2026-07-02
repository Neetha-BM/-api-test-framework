import os
from dotenv import load_dotenv

load_dotenv()

API_BASE_URL = os.getenv("API_BASE_URL", "https://restful-booker.herokuapp.com")
MOCK_API_URL = os.getenv("MOCK_API_URL", "http://127.0.0.1:5000")
AUTH_USERNAME = os.getenv("AUTH_USERNAME", "admin")
AUTH_PASSWORD = os.getenv("AUTH_PASSWORD", "password123")
RESPONSE_TIME_THRESHOLD_MS = int(os.getenv("RESPONSE_TIME_THRESHOLD_MS", "2000"))
