# Todo App - FastAPI & SQLite REST API

## Overview

A simple Todo REST API built with FastAPI and SQLite for managing todo items.

## Features

- Create, read, update, and delete todos
- SQLite database backend
- RESTful API endpoints
- Pydantic models for data validation

## Project Structure

```
todo-app/
├── app/
│   ├── database.py        # Database connection and session management
│   ├── models.py          # SQLAlchemy models
│   ├── schemas.py         # Pydantic schemas
│   ├── routers/
│   │   └── todos.py       # Todo related routes
│   └── main.py           # FastAPI application setup
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation
```

## Installation

1. Clone the repository
2. Create and activate a virtual environment
3. Install dependencies: `pip install -r requirements.txt`

## Running the Application

Start the FastAPI server:
```
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

## API Endpoints

- `GET /todos` - List all todos
- `GET /todos/{id}` - Get a specific todo
- `POST /todos` - Create a new todo
- `PUT /todos/{id}` - Update a todo
- `DELETE /todos/{id}` - Delete a todo

## Documentation

Interactive API documentation is available at:
- `http://localhost:8000/docs` (Swagger UI)
- `http://localhost:8000/redoc` (ReDoc)