# Indoor Humidity API

## 1. Overview

This project is an individual assignment in the Backend course at Nackademin. The purpose is to develop a REST API using Python and FastAPI.

The API is responsible for handling indoor humidity measurements. It receives measurements from a sensor, validates the incoming data, stores valid measurements in memory, and makes the latest measurement available through an API endpoint.

The project focuses on backend development, input validation, separation of responsibilities, and automated testing.

### Scope

The API handles indoor humidity measurements only.

The project includes:
- REST API endpoints implemented with FastAPI.
- Validation of incoming measurement data.
- In-memory storage of humidity measurements.
- Retrieval of the latest valid measurement.
- Automated tests using pytest.

The project does not include a user interface or a database.

## 2. Technologies

- Python
- FastAPI
- Pydantic
- pytest
- Uvicorn

## 3. Project Structure

The indoor humidity module is structured to separate responsibilities between different components.

```text
indoor_humidity_api/
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── modules/
│       ├── __init__.py
│       └── indoor_humidity/
│           ├── __init__.py
│           ├── dependencies.py
│           ├── models.py
│           ├── module.py
│           ├── repository.py
│           ├── router.py
│           ├── schemas.py
│           └── service.py
├── docs/
│   └── test_cases.md
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_indoor_humidity_api.py
│   ├── test_indoor_humidity_schema.py
│   └── test_indoor_humidity_service.py
├── .gitignore
├── README.md
└── requirements.txt
```

### Component Responsibilities

| Component | Responsibility |
|---|---|
| `router.py` | Defines the API endpoints and handles incoming HTTP requests and responses. |
| `schemas.py` | Defines the request and response schemas and validates incoming data. |
| `models.py` | Defines the humidity measurement model. |
| `service.py` | Contains the business logic, including validation and handling of measurements. |
| `repository.py` | Handles in-memory storage and retrieval of measurements. |
| `dependencies.py` | Provides dependencies to the API components. |
| `module.py` | Exposes the indoor humidity router for inclusion in the main FastAPI application.. |
| `main.py` | Creates the FastAPI application and includes the indoor humidity router. |
| `conftest.py` | Contains shared test fixtures, including isolated test dependencies. |

## 4. Data Model

A humidity measurement contains the following fields:

| Field | Type | Description |
|---|---|---|
| `device_id` | string | Identifier of the sensor. |
| `type` | string | Measurement type. Must be `humidity`. |
| `location` | string | Location of the sensor. Must be `inside`. |
| `value` | float | Measured relative humidity in percent. |
| `unit` | string | Unit of measurement. Must be `%`. |
| `timestamp` | datetime | Time when the measurement was taken. Must include timezone information. |

Example request body:

```json
{
  "device_id": "humidity-01",
  "type": "humidity",
  "location": "inside",
  "value": 45.5,
  "unit": "%",
  "timestamp": "2026-12-22T10:00:00+01:00"
}
```

## 5. API Endpoints

### POST `/humidity/`

Receives and validates a new humidity measurement.

**Successful response:**
- Status code: `201 Created`
- Response body: The created humidity measurement.

The measurement is stored only if it passes validation.

### GET `/humidity/latest`

Retrieves the latest valid humidity measurement.

**Successful response:**
- Status code: `200 OK`
- Response body: The latest humidity measurement.

**When no measurement is available:**
- Status code: `404 Not Found`
- Response body:

```json
{
  "detail": "No humidity measurement found"
}
```

## 6. Validation

Incoming measurements are validated before they are stored.

The following validation rules apply:

- All required fields must be present.
- `device_id` must not be empty or contain only whitespace.
- `type` must be `humidity`.
- `location` must be `inside`.
- `value` must be a finite number between `0` and `100`, inclusive.
- `unit` must be `%`.
- `timestamp` must be a valid datetime containing timezone information.

Invalid measurements are rejected with an appropriate validation response.

An invalid measurement must not overwrite the latest valid measurement.

## 7. Architecture and Design

The application uses a layered structure to separate responsibilities.

The request flow is:

```text
HTTP Request
    ↓
Router
    ↓
Schema Validation
    ↓
Service
    ↓
Repository
    ↓
In-memory Storage
```

The router handles HTTP communication, while the service contains the business logic. The repository is responsible for storing and retrieving measurements.

This separation makes the application easier to maintain, test, and extend.

Dependency injection is used to provide the required components to the application. The repository uses in-memory storage, meaning that measurements are not persisted when the application restarts.


## 8. Design Decisions and Reflections

### Separation of Responsibilities

The application is divided into separate components: router, schemas, models, service, repository, and dependencies.

This structure was chosen to separate HTTP handling, data validation, business logic, and storage. Each component has a specific responsibility, which makes the code easier to understand, test, and maintain.

### In-memory Storage

An in-memory repository was chosen to keep the implementation simple and focus on the API functionality and business logic.

The repository stores humidity measurements during runtime. The data is not persisted when the application restarts. A database could be introduced in a future version if persistent storage is required.

### Dependency Injection

Dependency injection is used to provide the service and repository to the application components.

This makes it possible to replace the regular dependencies with test-specific implementations. In the automated tests, a separate repository and service are created for each test, allowing the tests to run with an isolated and predictable state.

### Validation

Validation is performed at different levels of the application.

The schema validates the structure and format of incoming request data, while the service handles business rules related to humidity measurements.

This separation helps ensure that invalid measurements are rejected before they are stored.

### API Schema and Internal Model

The API schema uses camelCase for the `deviceId` field, while the internal Python model uses snake_case (`device_id`).

This allows the API to follow the expected request format while maintaining Python naming conventions internally. The schema and model have separate responsibilities, and the data is converted between them when processing a measurement.

### Latest Measurement Selection

The repository selects the latest humidity measurement based on its timestamp.

This approach ensures that the measurement with the most recent recorded time is returned, even if measurements are received in a different order.

### Automated Testing

Automated tests were implemented using pytest to verify the API functionality, validation rules, and service logic.

The tests use isolated dependencies to ensure that each test can be executed independently. This makes the test results repeatable and helps identify errors without relying on data from previous tests.


## 9. Installation and Running the API

### Prerequisites

- Python installed
- pip
- A terminal

### Install dependencies

```bash
pip install -r requirements.txt
```

### Start the API

```bash
uvicorn app.main:app --reload
```

The API should then be available at:

```text
http://127.0.0.1:8000
```

### API Documentation

FastAPI provides interactive API documentation through Swagger UI:

```text
http://127.0.0.1:8000/docs
```

The documentation can be used to send requests and inspect responses.

## 10. Automated Testing

Detailed test case documentation, including requirements, test names, expected results, and actual results, is available in [`docs/test_cases.md`](docs/test_cases.md).

Automated tests are implemented using pytest.

The tests cover:
- Successful creation of humidity measurements.
- Retrieval of the latest measurement.
- Handling of an empty repository.
- Validation of required fields.
- Validation of measurement type and location.
- Validation of humidity values and boundaries.
- Validation of unit and timestamp.
- Rejection of non-finite values in the service layer.
- Ensuring invalid measurements do not overwrite valid measurements.

Test fixtures provide an isolated and repeatable state for the tests.

### Run the tests

```bash
pytest
```

### Test Results

The complete test suite currently passes:

**46 passed**

### Integration test with ClimateRelay

The API was tested with the provided ClimateRelay application to verify that it can receive actual indoor humidity measurements. The relay successfully sent POST requests to the `/humidity/` endpoint, and the API responded with `HTTP 201 Created`, confirming that the measurements were successfully received and stored in memory.

## 11. AI Usage

ChatGPT was used as support during the development process.

The AI assistance from ChatGPT included:
- Explaining backend concepts and the responsibilities of different components.
- Discussing application structure and separation of responsibilities.
- Supporting the development of validation logic and automated tests.
- Explaining errors and assisting with troubleshooting.
- Reviewing test coverage against the assignment requirements.

The implementation and final decisions were made by the student. The student is responsible for understanding the code, its functionality, and the design choices made in the project.

## 12. Limitations and Future Improvements

The current implementation uses in-memory storage. This means that measurements are lost when the application restarts.

Possible future improvements include:
- Adding persistent storage using a database.
- Supporting multiple measurements and additional query parameters.
- Expanding automated test coverage.
- Improving logging and error handling.
- Add a user interface

---

**Author:** Hanna Jungar 
**Course:** Backend – Nackademin  
**Project:** REST API with Python and FastAPI, individual project for humidity module
