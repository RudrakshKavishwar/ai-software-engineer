from fastapi import APIRouter, Depends, HTTPException
from app.services.weather import get_weather_data
from app.schemas.weather import WeatherResponse
from . import config

router = APIRouter()

@router.get("/weather/{city}", response_model=WeatherResponse)
async def fetch_weather(city: str):
    weather_data = get_weather_data(city)
    if not weather_data:
        raise HTTPException(status_code=404, detail="City not found")
    return weather_data