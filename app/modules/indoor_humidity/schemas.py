
import math
from pydantic import BaseModel, field_validator
from datetime import datetime

class HumidityMeasurementSchema(BaseModel):
    deviceId: str
    type: str
    location: str
    value: float
    unit: str
    timestamp: datetime


    @field_validator("deviceId")
    @classmethod
    def validate_device_id(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("deviceId must not be empty or contain only whitespace")
        
        return value.strip()

    @field_validator("type")
    @classmethod
    def validate_type(cls, value: str) -> str:
        if value.strip().lower() != "humidity":
            raise ValueError("type must be humidity")
        
        return value.strip().lower()

    @field_validator("location")
    @classmethod
    def validate_location(cls, value: str) -> str:
        if value.strip().lower() != "inside":
            raise ValueError("location must be inside")
        
        return value.strip().lower()

    @field_validator("value")
    @classmethod
    def validate_value(cls, value: float) -> float:
        if not math.isfinite(value):
            raise ValueError("value must be a finite number")
        
        if value < 0 or value > 100:
            raise ValueError("value must be between 0-100")
        
        return value

    @field_validator("unit")
    @classmethod
    def validate_unit(cls, value: str) -> str:
        if value.strip() != "%":
            raise ValueError("unit must be %")
        
        return value.strip()

    @field_validator("timestamp")
    @classmethod
    def validate_timestamp(cls, value: datetime) -> datetime:
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("timestamp must include a timezone")
        
        return value
    