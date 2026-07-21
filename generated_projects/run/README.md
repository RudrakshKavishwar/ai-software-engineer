# Run - Daily Steps App

## Description
A FastAPI application for tracking daily steps. The app provides API endpoints to record, retrieve, and manage step count data.

## Installation

1. Clone the repository:
   git clone https://github.com/yourusername/run.git
   cd run

2. Install dependencies:
   pip install -r requirements.txt

3. Configure database:
   - Ensure PostgreSQL is running
   - Update database configuration in app/config.py

4. Run database migrations:
   alembic upgrade head

## Running the Application

Start the FastAPI server:
uvicorn app.main:app --reload

The API will be available at http://localhost:8000

## API Documentation

After starting the application, Swagger UI documentation will be available at:
http://localhost:8000/docs

## Project Structure

app/
├── config.py - Configuration settings
├── database.py - Database connection
├── models.py - Database models
├── schemas.py - Pydantic models
├── routers/
│   └── steps.py - Step count endpoints
└── main.py - FastAPI application setup

tests/
└── test_main.py - API tests

## Environment Variables

Configure these in your environment or app/config.py:

DATABASE_URL=postgresql://user:password@localhost:5432/dbname
APP_SECRET_KEY=your-secret-key

## License

MIT