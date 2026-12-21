from app.modules.indoor_humidity.repository import HumidityRepository
from app.modules.indoor_humidity.service import HumidityService
from app.modules.indoor_humidity.models import HumidityMeasurement
from datetime import datetime
import pytest
import math

def test__add_measurement__adds_valid_measurement():
    repository = HumidityRepository()
    service = HumidityService(repository)
    payload = {
            "device_id": "humidity-01",
            "type": "humidity",
            "location": "inside",
            "value": 45.5,
            "unit": "%",
            "timestamp": datetime.fromisoformat("2026-12-21T09:00:00+01:00")
    }
    measurement = HumidityMeasurement(**payload)
    
    service.add_measurement(measurement)
    saved_measurement = service.get_latest_measurement()

    assert saved_measurement == measurement

@pytest.mark.parametrize("value", [0, 100])
def test__add_measurement__accepts_boundary_values(value):
    repository = HumidityRepository()
    service = HumidityService(repository)
    payload = {
        "device_id": "humidity-01",
        "type": "humidity",
        "location": "inside",
        "value": value,
        "unit": "%",
        "timestamp": datetime.fromisoformat("2026-12-21T09:00:00+01:00")
    }
    measurement = HumidityMeasurement(**payload)

    service.add_measurement(measurement)

    assert service.get_latest_measurement() == measurement

@pytest.mark.parametrize("value", [-0.1, 100.1])
def test__add_measurement__rejects_out_of_range_value(value):
    repository = HumidityRepository()
    service = HumidityService(repository)
    payload = {
            "device_id": "humidity-01",
            "type": "humidity",
            "location": "inside",
            "value": value,
            "unit": "%",
            "timestamp": datetime.fromisoformat("2026-12-21T09:00:00+01:00")
    }
    measurement = HumidityMeasurement(**payload)

    with pytest.raises(ValueError):
        service.add_measurement(measurement)
    
    assert service.get_latest_measurement() is None

@pytest.mark.parametrize("value", [math.nan, -math.inf, math.inf])
def test__add_measurement__rejects_non_finite_values(value):
    repository = HumidityRepository()
    service = HumidityService(repository)
    payload = {
            "device_id": "humidity-01",
            "type": "humidity",
            "location": "inside",
            "value": value,
            "unit": "%",
            "timestamp": datetime.fromisoformat("2026-12-21T09:00:00+01:00")
    }
    measurement = HumidityMeasurement(**payload)

    with pytest.raises(ValueError):
        service.add_measurement(measurement)
    
    assert service.get_latest_measurement() is None

def test__add_measurement__invalid_value_does_not_replace_latest():
    repository = HumidityRepository()
    service = HumidityService(repository)
    valid_payload = {
            "device_id": "humidity-01",
            "type": "humidity",
            "location": "inside",
            "value": 45.5,
            "unit": "%",
            "timestamp": datetime.fromisoformat("2026-12-21T09:00:00+01:00")
    }
    valid_measurement = HumidityMeasurement(**valid_payload)
    invalid_payload = {
            "device_id": "humidity-01",
            "type": "humidity",
            "location": "inside",
            "value": 150,
            "unit": "%",
            "timestamp": datetime.fromisoformat("2026-12-21T09:00:00+01:00")
    }
    invalid_measurement = HumidityMeasurement(**invalid_payload)
    
    service.add_measurement(valid_measurement)
    with pytest.raises(ValueError):
        service.add_measurement(invalid_measurement)
    latest_measurement = service.get_latest_measurement()

    assert latest_measurement == valid_measurement

def test__get_latest_measurement__returns_measurement_with_latest_timestamp():
    repository = HumidityRepository()
    service = HumidityService(repository)
    payload_1 = {
            "device_id": "humidity-01",
            "type": "humidity",
            "location": "inside",
            "value": 45.5,
            "unit": "%",
            "timestamp": datetime.fromisoformat("2026-12-21T09:00:00+01:00")
    }
    measurement_1 = HumidityMeasurement(**payload_1)
    payload_2 = {
            "device_id": "humidity-01",
            "type": "humidity",
            "location": "inside",
            "value": 50.0,
            "unit": "%",
            "timestamp": datetime.fromisoformat("2026-12-21T08:30:00+01:00")
    }
    measurement_2 = HumidityMeasurement(**payload_2)
    
    service.add_measurement(measurement_1)
    service.add_measurement(measurement_2)
    latest_measurement = service.get_latest_measurement()

    assert latest_measurement == measurement_1

def test__get_latest_measurement__returns_none_when_empty():
    repository = HumidityRepository()
    service = HumidityService(repository)

    assert service.get_latest_measurement() is None
