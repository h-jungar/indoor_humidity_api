from app.modules.indoor_humidity.models import HumidityMeasurement

class HumidityRepository:

    def __init__(self):
        # Creates a list that saves measurements
        self.repository_list: list[HumidityMeasurement] = []

    def add_measurement(self, measurement: HumidityMeasurement) -> None:
        # Add measurement to list
        self.repository_list.append(measurement)

    def get_latest_measurement(self) -> HumidityMeasurement | None:
        # Return latest maeasurements,
        # or None if list is empty
        if not self.repository_list:
            return None

        return max(self.repository_list, key=lambda measurement: measurement.timestamp)
    