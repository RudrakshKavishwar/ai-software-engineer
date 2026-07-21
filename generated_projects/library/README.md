# Library Management System

## Overview

A FastAPI-based library management system for tracking books, users, and loans.

## Features

- Book management (CRUD operations)
- User management (CRUD operations)
- Loan tracking (checkout/return)
- RESTful API endpoints
- PostgreSQL database backend

## Project Structure

```
app/
├── api/
│   ├── v1/
│   │   ├── endpoints/
│   │   │   ├── books.py
│   │   │   ├── loans.py
│   │   │   └── users.py
├── core/
│   └── config.py
├── db/
│   └── models/
│       ├── books.py
│       ├── loans.py
│       └── users.py
├── schemas/
│   ├── books.py
│   ├── loans.py
│   └── users.py
├── services/
│   ├── books.py
│   ├── loans.py
│   └── users.py
└── main.py
```

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure database connection in `app/core/config.py`

3. Run application:
   ```bash
   uvicorn app.main:app --reload
   ```

## API Documentation

Access interactive API docs at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Environment Variables

Required environment variables:
- DATABASE_URL
- SECRET_KEY
- ALGORITHM
- ACCESS_TOKEN_EXPIRE_MINUTES

## Testing

Run tests:
```bash
pytest
```

## Contributing

Pull requests are welcome. For major changes, please open an issue first.