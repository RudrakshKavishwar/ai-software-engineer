import pytest
from app.services.weather import WeatherService
from app.schemas.weather import WeatherResponse
from app.config import settings
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_get_weather_by_city_success():
    async with AsyncClient() as client:
        service = WeatherService(client)
        response = await service.get_weather_by_city("London")
        assert isinstance(response, WeatherResponse)
        assert response.city == "London"
        assert response.temperature is not None
        assert response.description is not None

@pytest.mark.asyncio
async def test_get_weather_by_city_not_found():
    async with AsyncClient() as client:
        service = WeatherService(client)
        response = await service.get_weather_by_city("InvalidCityName")
        assert response is None

@pytest.mark.asyncio
async def test_get_weather_by_coordinates_success():
    async with AsyncClient() as client:
        service = WeatherService(client)
        response = await service.get_weather_by_coordinates(51.5074, -0.1278)
        assert isinstance(response, WeatherResponse)
        assert response.city == "London"
        assert response.temperature is not None
        assert response.description is not None

@pytest.mark.asyncio
async def test_get_weather_by_coordinates_not_found():
    async with AsyncClient() as client:
        service = WeatherService(client)
        response = await service.get_weather_by_coordinates(0.0, 0.0)
        assert response is None