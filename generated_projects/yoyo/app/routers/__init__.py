from fastapi import APIRouter
from app.services.weather import get_weather_data
from app.schemas.weather import WeatherResponse

router = APIRouter()

@router.get("/weather", response_model=WeatherResponse)
async def get_weather(location: str):
    return get_weather_data(location)