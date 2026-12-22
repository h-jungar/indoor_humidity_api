from fastapi import FastAPI
from app.modules.indoor_humidity.module import humidity_router

app = FastAPI()

app.include_router(humidity_router)