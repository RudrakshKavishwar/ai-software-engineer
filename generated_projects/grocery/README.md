# Grocery Management App

## Overview
A FastAPI-based application for managing grocery items with PostgreSQL database backend.

## Project Structure
```
grocery/
├── app/
│   ├── api/
│   │   ├── __init__.py
│   │   └── grocery.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   └── grocery.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── grocery.py
│   └── main.py
├── requirements.txt
└── README.md
```

## Installation
1. Clone the repository
2. Create and activate virtual environment
3. Install dependencies: `pip install -r requirements.txt`
4. Configure PostgreSQL connection in app/main.py
5. Run migrations (Alembic)

## API Endpoints
- GET /groceries - List all grocery items
- GET /groceries/{id} - Get specific grocery item
- POST /groceries - Create new grocery item
- PUT /groceries/{id} - Update existing grocery item
- DELETE /groceries/{id} - Delete grocery item

## Running the Application
Start the server: `uvicorn app.main:app --reload`

## Database Schema
The application uses a simple grocery model with fields:
- id (primary key)
- name
- quantity
- price
- created_at
- updated_at

## Dependencies
- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic
- Uvicorn

## Testing
Run tests with pytest (test files to be added)

## Contributing
Pull requests welcome. Please follow existing code style.