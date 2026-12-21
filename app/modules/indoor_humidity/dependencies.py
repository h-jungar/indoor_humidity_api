from app.modules.indoor_humidity.repository import HumidityRepository
from app.modules.indoor_humidity.service import HumidityService

humidity_repository = HumidityRepository()

humidity_service = HumidityService(humidity_repository)

def get_humidity_service() -> HumidityService:
    return humidity_service
