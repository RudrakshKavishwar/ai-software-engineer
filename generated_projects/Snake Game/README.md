# Snake Game API

## Overview

A FastAPI-based snake game backend with PostgreSQL database support. This project provides RESTful endpoints to manage game state, scores, and player information.

## Project Structure

```
.
├── app/
│   ├── database.py         - Database connection config
│   ├── game/
│   │   ├── models.py       - Database models
│   │   ├── schemas.py      - Pydantic schemas
│   │   ├── service.py      - Business logic
│   │   └── routes.py       - API endpoints
│   └── main.py            - FastAPI app instance
├── tests/
│   └── test_api.py        - API test cases
├── .env.example           - Environment variables template
└── requirements.txt       - Python dependencies
```

## Setup

1. Clone the repository
2. Create and activate virtual environment
3. Install dependencies: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and configure your database connection
5. Run database migrations (see Database Setup section)
6. Start the server: `uvicorn app.main:app --reload`

## Database Setup

1. Ensure PostgreSQL is running
2. Create database from models:
   ```
   python -m app.database
   ```

## API Endpoints

- POST /game/start - Start new game
- GET /game/{game_id} - Get game state
- POST /game/{game_id}/move - Make move
- GET /scores - Get all scores
- GET /scores/{player_name} - Get player scores

## Testing

Run tests with:
```
python -m pytest tests/
```

## Environment Variables

See `.env.example` for required configuration. Key variables:
- DATABASE_URL
- SECRET_KEY
- DEBUG_MODE

## Contribution

Pull requests welcome. Follow existing code style and structure.