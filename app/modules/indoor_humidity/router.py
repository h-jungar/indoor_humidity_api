from app.modules.indoor_humidity.schemas import HumidityMeasurementSchema
from app.modules.indoor_humidity.dependencies import get_humidity_service
from app.modules.indoor_humidity.service import HumidityService
from fastapi import APIRouter, Depends, HTTPException

router = APIRouter(prefix="/humidity")

@router.post("/", status_code=201, response_model=HumidityMeasurementSchema)
def add_humidity_measurement(
    measurement: HumidityMeasurementSchema,
    service: HumidityService = Depends(get_humidity_service)
):
    service.add_measurement(measurement)
    return measurement

@router.get("/latest", response_model=HumidityMeasurementSchema)
def get_latest_humidity_measurement(
    service: HumidityService = Depends(get_humidity_service)
):
    measurement = service.get_latest_measurement()

    if measurement is None:
        raise HTTPException(
            status_code=404,
            detail="No humidity measurement found"
        )
    return measurement
