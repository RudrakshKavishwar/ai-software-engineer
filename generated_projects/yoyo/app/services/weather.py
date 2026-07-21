from typing import Optional
import httpx
from pydantic import ValidationError
from app.config import settings
from app.schemas.weather import WeatherResponse

class WeatherService:
    def __init__(self):
        self.base_url = settings.WEATHER_API_URL
        self.api_key = settings.WEATHER_API_KEY

    async def get_weather(self, city: str) -> Optional[WeatherResponse]:
        params = {
            'q': city,
            'appid': self.api_key,
            'units': 'metric'
        }

        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(
                    f"{self.base_url}/weather",
                    params=params
                )
                response.raise_for_status()
                weather_data = response.json()
                return WeatherResponse(**weather_data)
            except (httpx.HTTPError, ValidationError):
                return None

weather_service = WeatherService()