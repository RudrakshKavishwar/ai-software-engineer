from typing import Optional
from pydantic import BaseModel


class WeatherBase(BaseModel):
    city: str
    country: str
    temperature: float
    humidity: int
    condition: str
    wind_speed: float
    wind_direction: str
    pressure: int
    visibility: Optional[int] = None
    cloudiness: Optional[int] = None


class WeatherCreate(WeatherBase):
    pass


class WeatherUpdate(BaseModel):
    temperature: Optional[float] = None
    humidity: Optional[int] = None
    condition: Optional[str] = None
    wind_speed: Optional[float] = None
    wind_direction: Optional[str] = None
    pressure: Optional[int] = None
    visibility: Optional[int] = None
    cloudiness: Optional[int] = None


class Weather(WeatherBase):
    id: int

    class Config:
        orm_mode = True