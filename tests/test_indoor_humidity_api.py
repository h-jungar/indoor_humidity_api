import pytest

def test__get_latest_humidity__when_empty__returns_404(client):
    response = client.get("/humidity/latest")

    assert response.status_code == 404
    assert response.json()["detail"] == "No humidity measurement found"

def test__add_humidity__valid_measurement__returns_201(client):
    payload = {
        "deviceId": "sensor-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-22T10:00:00+01:00"
    }

    response = client.post("/humidity/", json=payload)
    response_data = response.json()

    assert response.status_code == 201
    assert response_data["deviceId"] == "sensor-01"
    assert response_data["type"] == "humidity"
    assert response_data["location"] == "inside"
    assert response_data["value"] == 45.5
    assert response_data["unit"] == "%"
    assert response_data["timestamp"] == "2026-12-22T10:00:00+01:00"

def test__get_latest_humidity__after_post__returns_posted_measurement(client):
    payload = {
        "deviceId": "sensor-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-22T10:00:00+01:00"
    }
    post_response = client.post("/humidity/", json=payload)

    get_response = client.get("/humidity/latest")
    response_data = get_response.json()

    assert post_response.status_code == 201
    assert get_response.status_code == 200
    assert response_data["deviceId"] == "sensor-01"
    assert response_data["type"] == "humidity"
    assert response_data["location"] == "inside"
    assert response_data["value"] == 45.5
    assert response_data["unit"] == "%"
    assert response_data["timestamp"] == "2026-12-22T10:00:00+01:00"

@pytest.mark.parametrize(
    "missing_field",
    ["deviceId", "type", "location", "value", "unit", "timestamp"]
)
def test__add_humidity__missing_required_field__returns_422(client, missing_field):
    payload = {
        "deviceId": "sensor-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-22T10:00:00+01:00"
    }
    payload.pop(missing_field)

    response = client.post("/humidity/", json=payload)

    assert response.status_code == 422

@pytest.mark.parametrize(
    "deviceId",
    ["", "   "]
)
def test__add_humidity__blank_deviceId__returns_422(client, deviceId):
    payload = {
        "deviceId": deviceId,
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-22T10:00:00+01:00"
    }

    response = client.post("/humidity/", json=payload)

    assert response.status_code == 422
    assert response.json()["detail"][0]["msg"] == "Value error, deviceId must not be empty or contain only whitespace"

@pytest.mark.parametrize(
    "measurement_type",
    ["temperature", "pressure"]
)
def test__add_humidity__invalid_type__returns_422(client, measurement_type):
    payload = {
        "deviceId": "sensor-01",
        "type": measurement_type,
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-22T10:00:00+01:00"
    }
    
    response = client.post("/humidity/", json=payload)

    assert response.status_code == 422
    assert response.json()["detail"][0]["msg"] == "Value error, type must be humidity"

def test__add_humidity__invalid_location__returns_422(client):
    payload = {
        "deviceId": "sensor-01",
        "type": "humidity",
        "location": "outside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-22T10:00:00+01:00"
    }

    response = client.post("/humidity/", json=payload)

    assert response.status_code == 422

@pytest.mark.parametrize(
    "value",
    [0, 100]
)
def test__add_humidity__accepts_boundary_values__returns_201(client, value):
    payload = {
        "deviceId": "sensor-01",
        "type": "humidity",
        "location": "inside",
        "value": value,
        "unit": "%",
        "timestamp": "2026-12-22T10:00:00+01:00"
    }

    response = client.post("/humidity/", json=payload)

    assert response.status_code == 201
    assert response.json()["value"] == value

@pytest.mark.parametrize(
    "value",
    [-0.1, 100.1]
)
def test__add_humidity__value_outside_range__returns_422(client, value):
    payload = {
        "deviceId": "sensor-01",
        "type": "humidity",
        "location": "inside",
        "value": value,
        "unit": "%",
        "timestamp": "2026-12-22T10:00:00+01:00"
    }

    response = client.post("/humidity/", json=payload)

    assert response.status_code == 422

def test__add_humidity__invalid_unit__returns_422(client):
    payload = {
        "deviceId": "sensor-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "°C",
        "timestamp": "2026-12-22T10:00:00+01:00"
    }

    response = client.post("/humidity/", json=payload)

    assert response.status_code == 422

@pytest.mark.parametrize(
    "timestamp, expected_msg",
    [
        (
            "not-a-date",
            "Input should be a valid datetime or date, invalid character in year"
        ),
        (
            "2026-12-22T10:00:00",
            "Value error, timestamp must include a timezone"
        )
    ]
)
def test__add_humidity__invalid_timestamp__returns_422(client, timestamp, expected_msg):
    payload = {
        "deviceId": "sensor-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": timestamp
    }

    response = client.post("/humidity/", json=payload)

    assert response.status_code == 422
    assert response.json()["detail"][0]["msg"] == expected_msg

def test__add_humidity__invalid_measurement__does_not_overwrite_latest(client):
    valid_payload = {
        "deviceId": "sensor-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-22T10:00:00+01:00"
    }
    invalid_payload = {
        "deviceId": "sensor-01",
        "type": "humidity",
        "location": "inside",
        "value": 101,
        "unit": "%",
        "timestamp": "2026-12-22T11:00:00+01:00"
    }
    valid_response = client.post("/humidity/", json=valid_payload)
    invalid_response = client.post("/humidity/", json=invalid_payload)

    get_response = client.get("/humidity/latest")
    response_data = get_response.json()

    assert valid_response.status_code == 201
    assert invalid_response.status_code == 422
    assert get_response.status_code == 200
    assert response_data["value"] == 45.5
    assert response_data["timestamp"] == "2026-12-22T10:00:00+01:00"
    