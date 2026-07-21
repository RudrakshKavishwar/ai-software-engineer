# Yoyo - Weather Application

## Overview
Yoyo is a weather application that provides current weather information. The application is built with Python using FastAPI framework.

## Project Structure
- `app/config.py` - Configuration settings
- `app/schemas/` - Pydantic models
- `app/services/` - Business logic
- `app/routers/` - API endpoints
- `tests/` - Test cases
- `main.py` - Application entry point

## Installation
1. Clone the repository
2. Create virtual environment: `python -m venv venv`
3. Activate virtual environment
4. Install dependencies: `pip install -r requirements.txt`

## Configuration
Configure your environment variables in `app/config.py`:
- OPENWEATHER_API_KEY - API key for OpenWeatherMap
- OPENWEATHER_BASE_URL - Base URL for OpenWeatherMap API

## Running the Application
Start the application: `uvicorn app.main:app --reload`

The API will be available at: `http://localhost:8000`

## API Documentation
After starting the application, access interactive API docs:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Testing
Run tests: `pytest tests/`

## Dependencies
See requirements.txt for complete list

## Contributing
Pull requests are welcome. For major changes, please open an issue first.

## License
MIT