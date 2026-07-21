import logging
from typing import Optional, Dict, Any
from datetime import datetime

from fastapi import HTTPException
from pydantic import ValidationError

from app.schemas.weather import WeatherResponse
from app.config import settings

logger = logging.getLogger(__name__)

def validate_lat_lon(lat: float, lon: float) -> None:
    """Validate latitude and longitude values."""
    if not (-90 <= lat <= 90):
        raise HTTPException(status_code=400, detail="Latitude must be between -90 and 90")
    if not (-180 <= lon <= 180):
        raise HTTPException(status_code=400, detail="Longitude must be between -180 and 180")

def parse_weather_data(data: Dict[str, Any]) -> WeatherResponse:
    """Parse raw weather data into WeatherResponse schema."""
    try:
        return WeatherResponse(
            temperature=data.get('main', {}).get('temp'),
            humidity=data.get('main', {}).get('humidity'),
            wind_speed=data.get('wind', {}).get('speed'),
            conditions=data.get('weather', [{}])[0].get('main'),
            timestamp=datetime.utcnow()
        )
    except ValidationError as e:
        logger.error(f"Failed to validate weather data: {e}")
        raise HTTPException(status_code=500, detail="Invalid weather data format")

def build_weather_api_url(lat: float, lon: float) -> str:
    """Construct the weather API URL using coordinates."""
    base_url = settings.WEATHER_API_URL
    api_key = settings.WEATHER_API_KEY
    return f"{base_url}?lat={lat}&lon={lon}&appid={api_key}&units=metric"

def handle_api_error(status_code: int, detail: str) -> None:
    """Handle API errors with appropriate logging and exceptions."""
    logger.error(f"Weather API error - Status: {status_code}, Detail: {detail}")
    if status_code == 401:
        raise HTTPException(status_code=401, detail="Invalid API key")
    elif status_code == 404:
        raise HTTPException(status_code=404, detail="Weather data not found")
    else:
        raise HTTPException(status_code=500, detail="Failed to fetch weather data")