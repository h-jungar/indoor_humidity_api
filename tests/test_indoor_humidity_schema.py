from app.modules.indoor_humidity.schemas import HumidityMeasurementSchema
import pytest
from pydantic import ValidationError
import math

def test__valid_humidity_measurement__is_normalized_and_accepted():
    payload = {
            "deviceId": "  humidity-01  ",
            "type": " HUMIDITY ",
            "location": " INSIDE ",
            "value": 45.5,
            "unit": " % ",
            "timestamp": "2026-12-21T09:00:00+01:00"
    }

    measurement = HumidityMeasurementSchema(**payload)

    assert measurement.deviceId == "humidity-01"
    assert measurement.type == "humidity"
    assert measurement.location == "inside"
    assert measurement.value == 45.5
    assert measurement.unit == "%"

def test__invalid_deviceId__raises_validation_error():
    payload = {
            "deviceId": "   ",
            "type": "humidity",
            "location": "inside",
            "value": 45.5,
            "unit": "%",
            "timestamp": "2026-12-21T09:00:00+01:00"
    }

    with pytest.raises(ValidationError):
        HumidityMeasurementSchema(**payload)

def test__invalid_type__raises_validation_error():
    payload = {
            "deviceId": "humidity-01",
            "type": "temperature",
            "location": "inside",
            "value": 45.5,
            "unit": "%",
            "timestamp": "2026-12-21T09:00:00+01:00"
    }

    with pytest.raises(ValidationError):
        HumidityMeasurementSchema(**payload)

def test__invalid_location__raises_validation_error():
    payload = {
            "deviceId": "humidity-01",
            "type": "humidity",
            "location": "outside",
            "value": 45.5,
            "unit": "%",
            "timestamp": "2026-12-21T09:00:00+01:00"
    }

    with pytest.raises(ValidationError):
        HumidityMeasurementSchema(**payload)

@pytest.mark.parametrize("value", [0, 100])
def test__valid_boundary_values__are_accepted(value):
    payload = {
            "deviceId": "humidity-01",
            "type": "humidity",
            "location": "inside",
            "value": value,
            "unit": "%",
            "timestamp": "2026-12-21T09:00:00+01:00"
    }

    measurement = HumidityMeasurementSchema(**payload)

    assert measurement.value == value

@pytest.mark.parametrize("value", [-0.1, 100.1])
def test__values_outside_boundary__raises_validation_error(value):
    payload = {
            "deviceId": "humidity-01",
            "type": "humidity",
            "location": "inside",
            "value": value,
            "unit": "%",
            "timestamp": "2026-12-21T09:00:00+01:00"
    }

    with pytest.raises(ValidationError):
        HumidityMeasurementSchema(**payload)

@pytest.mark.parametrize("value", [math.nan, -math.inf, math.inf])
def test__nonfinite_value__raises_validation_error(value):
    payload = {
            "deviceId": "humidity-01",
            "type": "humidity",
            "location": "inside",
            "value": value,
            "unit": "%",
            "timestamp": "2026-12-21T09:00:00+01:00"
    }

    with pytest.raises(ValidationError):
        HumidityMeasurementSchema(**payload)

def test__invalid_unit__raises_validation_error():
    payload = {
            "deviceId": "humidity-01",
            "type": "humidity",
            "location": "inside",
            "value": 45.5,
            "unit": "°C",
            "timestamp": "2026-12-21T09:00:00+01:00"
    }

    with pytest.raises(ValidationError):
        HumidityMeasurementSchema(**payload)

def test__timestamp_without_timezone__raises_validation_error():
    payload = {
            "deviceId": "humidity-01",
            "type": "humidity",
            "location": "inside",
            "value": 45.5,
            "unit": "%",
            "timestamp": "2026-12-21T09:00:00"
    }

    with pytest.raises(ValidationError):
            HumidityMeasurementSchema(**payload)
