import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.schemas.weather import WeatherResponse
from app.config import settings

client = TestClient(app)

def test_get_weather_success():
    response = client.get(
        "/api/weather",
        params={"city": "London", "country": "UK"}
    )
    assert response.status_code == 200
    weather_data = response.json()
    assert "temperature" in weather_data
    assert "conditions" in weather_data
    assert "humidity" in weather_data
    assert "wind_speed" in weather_data

def test_get_weather_missing_params():
    response = client.get("/api/weather")
    assert response.status_code == 422
    assert "detail" in response.json()

def test_get_weather_invalid_city():
    response = client.get(
        "/api/weather",
        params={"city": "InvalidCityName", "country": "XX"}
    )
    assert response.status_code == 404
    assert "detail" in response.json()

def test_get_weather_cache_header():
    response = client.get(
        "/api/weather",
        params={"city": "London", "country": "UK"}
    )
    assert response.status_code == 200
    assert "Cache-Control" in response.headers
    assert f"max-age={settings.cache_expiration}" in response.headers["Cache-Control"]