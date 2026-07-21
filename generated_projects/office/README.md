# Office Management Application

## Overview
This is a FastAPI-based office management application designed to handle employee, department, and task management. The application uses PostgreSQL as its database backend.

## Features
- Employee management (create, read, update, delete)
- Department management (create, read, update, delete)
- Task management (create, read, update, delete)
- RESTful API endpoints
- Database integration with PostgreSQL
- Pydantic schemas for data validation

## Prerequisites
- Python 3.7+
- PostgreSQL
- pip

## Installation
1. Clone the repository
2. Create and activate a virtual environment
3. Install dependencies: `pip install -r requirements.txt`
4. Set up your PostgreSQL database
5. Configure database connection in `config.py`

## Project Structure
```
office/
├── requirements.txt         - Project dependencies
├── config.py                - Configuration settings
├── app/
│   ├── database.py          - Database connection setup
│   ├── models.py            - SQLAlchemy models
│   ├── schemas.py           - Pydantic schemas
│   ├── main.py              - FastAPI application instance
│   └── routers/
│       ├── employees.py     - Employee-related endpoints
│       ├── departments.py   - Department-related endpoints
│       └── tasks.py         - Task-related endpoints
```

## Running the Application
Start the FastAPI server:
`uvicorn app.main:app --reload`

## API Documentation
After starting the server, access the interactive API documentation at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Environment Variables
Configure the following in `config.py`:
- DATABASE_URL: PostgreSQL connection string
- SECRET_KEY: Application secret key
- ALGORITHM: JWT algorithm
- ACCESS_TOKEN_EXPIRE_MINUTES: Token expiration time

## Contributing
Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

## License
[MIT]