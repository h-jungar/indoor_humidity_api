
from app.modules.indoor_humidity.repository import HumidityRepository
from app.modules.indoor_humidity.service import HumidityService
from app.modules.indoor_humidity.dependencies import get_humidity_service
from app.main import app
from fastapi.testclient import TestClient
import pytest


@pytest.fixture
def client():
    test_repository = HumidityRepository()
    test_service = HumidityService(test_repository)

    def get_test_service():
        return test_service

    app.dependency_overrides[get_humidity_service] = get_test_service

    test_client = TestClient(app)

    try:
        yield test_client
    finally:
        app.dependency_overrides.pop(get_humidity_service, None)
