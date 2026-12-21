from app.modules.indoor_humidity.models import HumidityMeasurement
from app.modules.indoor_humidity.repository import HumidityRepository
import math

class HumidityService:
    def __init__(self, humidity_repository: HumidityRepository):
        self.humidity_repository = humidity_repository

    def add_measurement(self, measurement: HumidityMeasurement) -> None:
        if not math.isfinite(measurement.value):
            raise ValueError("value must be a finite number")
                
        if measurement.value < 0 or measurement.value > 100:
            raise ValueError("value must be between 0-100")
        
        self.humidity_repository.add_measurement(measurement)

    def get_latest_measurement(self) -> HumidityMeasurement | None:
        return self.humidity_repository.get_latest_measurement()
