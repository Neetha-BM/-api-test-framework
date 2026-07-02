# API Test Automation Framework

A data-driven API testing framework built with **Python**, **pytest**, and **requests**, featuring JSON schema validation, environment management, and a bundled mock API for offline testing.

## Architecture

```
api-test-framework/
├── api_client/                   # API client layer
│   └── booking_client.py         # Restful-Booker client with CRUD methods
├── tests/                        # Test suites
│   ├── conftest.py               # Fixtures, test data loaders, mock server
│   ├── test_health.py            # Health check & response time tests
│   ├── test_auth.py              # Authentication tests
│   ├── test_booking_crud.py      # CRUD operations & schema validation
│   ├── test_negative.py          # Error scenarios & auth enforcement
│   └── test_mock_api.py          # Tests against local Flask mock API
├── test_data/
│   └── bookings.json             # Test data (valid, invalid, updates)
├── schemas/                      # JSON schemas for response validation
│   ├── booking_schema.json
│   └── create_booking_response_schema.json
├── mock_api/
│   └── app.py                    # Flask mock API (self-contained)
├── utils/
│   └── config.py                 # Environment configuration
├── .github/workflows/
│   └── tests.yml                 # CI pipeline
├── pytest.ini                    # pytest configuration & markers
├── requirements.txt              # Python dependencies
└── .env.example                  # Environment variables template
```

## Key Features

- **API Client Pattern** — Clean abstraction over HTTP calls with session management
- **Data-Driven Tests** — External JSON test data files for easy maintenance
- **JSON Schema Validation** — Automated response structure verification
- **Dual Test Targets** — Real API (Restful-Booker) + self-contained Flask mock
- **Response Time Assertions** — Performance threshold checking
- **Environment Management** — `.env`-based config for dev/staging/prod
- **Allure Reporting** — Rich HTML reports with test categorization

## Setup

```bash
# Clone and install
git clone <repo-url>
cd api-test-framework
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Copy environment config
cp .env.example .env
```

## Running Tests

```bash
# Run all tests (excluding mock — requires server)
pytest -m "not mock"

# Run with Allure reporting
pytest --alluredir=allure-results -m "not mock"
allure serve allure-results

# Run by marker
pytest -m smoke            # Quick sanity tests
pytest -m crud             # CRUD operation tests
pytest -m auth             # Authentication tests
pytest -m negative         # Error scenario tests
pytest -m schema           # Schema validation tests

# Run mock API tests (starts Flask server automatically)
pytest -m mock

# Run all tests including mock
pytest
```

## Test Coverage

| Feature           | Tests | Scenarios                                          |
|-------------------|-------|---------------------------------------------------|
| Health Check      | 2     | Ping endpoint, response time                      |
| Authentication    | 3     | Valid auth, invalid creds, empty body              |
| CRUD Operations   | 9     | Create, read, list, update, partial update, delete |
| Negative Tests    | 4     | 404, unauthorized update/delete, name filter       |
| Mock API          | 6     | Full CRUD + auth against local Flask server        |
| **Total**         | **24**|                                                    |

## API Under Test

**Restful-Booker** — A RESTful API for hotel booking management
- Base URL: `https://restful-booker.herokuapp.com`
- Docs: `https://restful-booker.herokuapp.com/apidoc/`

## Technologies

- **Python 3.12+**
- **requests** — HTTP client
- **pytest** — Test runner with fixtures and markers
- **jsonschema** — Response schema validation
- **Flask** — Mock API server
- **Allure** — Test reporting
- **GitHub Actions** — CI/CD

## Author

Neetha B. — Senior QA Automation Engineer
