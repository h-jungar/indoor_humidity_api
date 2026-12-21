from dataclasses import dataclass
from datetime import datetime

@dataclass
class HumidityMeasurement:
    deviceId: str
    type: str
    location: str
    value: float
    unit: str
    timestamp: datetime
