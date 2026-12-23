# Test Case Documentation — Indoor Humidity API

## Test execution

The complete test suite was executed using `pytest`.

**Actual overall result: 46 passed in 0.45s.**

Parametrized tests are grouped by test function; actual results summarize all parameter cases.

## API tests

| Requirement | Test name / procedure | Expected result | Actual result |
|---|---|---|---|
| Empty API storage must return a clear response. | `test__get_latest_humidity__when_empty__returns_404` — GET `/humidity/latest` with no measurement. | HTTP 404; body contains `detail: "No humidity measurement found"`. | Passed; status and exact detail verified. |
| Valid measurement is accepted. | `test__add_humidity__valid_measurement__returns_201` — POST valid payload. | HTTP 201; body contains all six expected fields and submitted values. | Passed; HTTP 201 and all field values verified. |
| Submitted measurement is retrievable. | `test__get_latest_humidity__after_post__returns_posted_measurement` — POST then GET latest. | POST 201; GET 200 and returns the submitted measurement with all fields. | Passed; statuses and all fields verified. |
| All required fields must be present. | `test__add_humidity__missing_required_field__returns_422` — parametrized missing `deviceId`, `type`, `location`, `value`, `unit`, `timestamp`. | Each request returns HTTP 422. | Passed for all six cases. |
| `deviceId` must not be blank. | `test__add_humidity__blank_deviceId__returns_422` — empty and whitespace-only values. | HTTP 422 and expected validation message. | Passed for both cases; status and message verified. |
| Type must be humidity. | `test__add_humidity__invalid_type__returns_422` — `temperature` and `pressure`. | HTTP 422 and expected validation message. | Passed for both cases; status and message verified. |
| Location must be inside. | `test__add_humidity__invalid_location__returns_422` — location `outside`. | HTTP 422. | Passed; HTTP 422 returned. |
| 0 and 100 are valid boundary values. | `test__add_humidity__accepts_boundary_values__returns_201` — values 0 and 100. | HTTP 201 and response value equals input. | Passed for both boundary values. |
| Values outside 0–100 are rejected. | `test__add_humidity__value_outside_range__returns_422` — values -0.1 and 100.1. | HTTP 422. | Passed for both values. |
| Unit must be `%`. | `test__add_humidity__invalid_unit__returns_422` — unit `°C`. | HTTP 422. | Passed; HTTP 422 returned. |
| Timestamp must be valid and timezone-aware. | `test__add_humidity__invalid_timestamp__returns_422` — invalid string and datetime without timezone. | HTTP 422 with corresponding validation message. | Passed for both cases; status and messages verified. |
| Invalid measurement must not overwrite latest valid measurement. | `test__add_humidity__invalid_measurement__does_not_overwrite_latest` — POST valid, POST invalid value 101 with later timestamp, then GET latest. | Valid POST 201, invalid POST 422, GET 200; latest remains the valid measurement. | Passed; status codes, value, and timestamp verified. |

## Schema tests

| Requirement | Test name / procedure | Expected result | Actual result |
|---|---|---|---|
| Valid input is normalized and accepted. | `test__valid_humidity_measurement__is_normalized_and_accepted` — create schema with surrounding whitespace and uppercase strings. | Values are normalized; numeric value remains 45.5. | Passed; normalized values verified. |
| Blank device ID is invalid. | `test__invalid_deviceId__raises_validation_error` — whitespace-only ID. | Pydantic `ValidationError`. | Passed; error raised. |
| Type must be humidity. | `test__invalid_type__raises_validation_error` — type `temperature`. | Pydantic `ValidationError`. | Passed; error raised. |
| Location must be inside. | `test__invalid_location__raises_validation_error` — location `outside`. | Pydantic `ValidationError`. | Passed; error raised. |
| Boundary values are accepted. | `test__valid_boundary_values__are_accepted` — values 0 and 100. | Schema accepts and retains each value. | Passed for both values. |
| Values outside range are rejected. | `test__values_outside_boundary__raises_validation_error` — values -0.1 and 100.1. | Pydantic `ValidationError`. | Passed for both values; errors raised. |
| Non-finite values are rejected. | `test__nonfinite_value__raises_validation_error` — NaN, negative infinity, positive infinity. | Pydantic `ValidationError`. | Passed for all three values; errors raised. |
| Unit must be `%`. | `test__invalid_unit__raises_validation_error` — unit `°C`. | Pydantic `ValidationError`. | Passed; error raised. |
| Timestamp must include timezone. | `test__timestamp_without_timezone__raises_validation_error` — datetime without timezone. | Pydantic `ValidationError`. | Passed; error raised. |

## Service tests

| Requirement | Test name / procedure | Expected result | Actual result |
|---|---|---|---|
| Valid measurement is stored and retrievable. | `test__add_measurement__adds_valid_measurement`. | Latest measurement equals submitted measurement. | Passed; equality verified. |
| Boundary values 0 and 100 are accepted. | `test__add_measurement__accepts_boundary_values` — values 0 and 100. | Measurement is accepted and returned as latest. | Passed for both values. |
| Values outside 0–100 are rejected. | `test__add_measurement__rejects_out_of_range_value` — -0.1 and 100.1. | `ValueError`; no measurement stored. | Passed for both; exception raised and latest was `None`. |
| Non-finite values are rejected. | `test__add_measurement__rejects_non_finite_values` — NaN and ±infinity. | `ValueError`; no measurement stored. | Passed for all three; exception raised and latest was `None`. |
| Invalid measurement does not replace valid measurement. | `test__add_measurement__invalid_value_does_not_replace_latest`. | Invalid add raises `ValueError`; latest remains valid measurement. | Passed; latest remained equal to valid measurement. |
| Latest is determined by timestamp. | `test__get_latest_measurement__returns_measurement_with_latest_timestamp` — add a newer timestamp, then an older one. | Measurement with the most recent timestamp is returned. | Passed; measurement with later timestamp returned. |
| Empty service returns no measurement. | `test__get_latest_measurement__returns_none_when_empty`. | Returns `None`. | Passed; `None` returned. |
