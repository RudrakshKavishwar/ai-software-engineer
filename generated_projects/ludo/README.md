# Ludo Game API

## Overview
This is a FastAPI-based backend for an Indian Ludo game. It provides RESTful APIs to manage players and games.

## Tech Stack
- FastAPI
- PostgreSQL
- SQLAlchemy (ORM)
- Pydantic (Data validation)

## Project Structure
```
ludo/
├── app/
│   ├── api/
│   │   ├── __init__.py
│   │   ├── game.py
│   │   └── player.py
│   ├── database.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── game.py
│   │   └── player.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── game.py
│   │   └── player.py
│   └── main.py
├── requirements.txt
└── tests/
    ├── test_api.py
    └── test_models.py
```

## API Endpoints
### Players
- `POST /api/players/`: Create a new player
- `GET /api/players/`: List all players
- `GET /api/players/{player_id}`: Get player details
- `PUT /api/players/{player_id}`: Update player
- `DELETE /api/players/{player_id}`: Delete player

### Games
- `POST /api/games/`: Create a new game
- `GET /api/games/`: List all games
- `GET /api/games/{game_id}`: Get game details
- `PUT /api/games/{game_id}`: Update game state
- `DELETE /api/games/{game_id}`: Delete game

## Installation
1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Set up PostgreSQL database
4. Configure database connection in `app/database.py`
5. Run migrations if needed
6. Start the server: `uvicorn app.main:app --reload`

## Running Tests
Execute tests using: `pytest tests/`

## Environment Variables
You may need to set these environment variables:
- `DATABASE_URL`: PostgreSQL connection string
- `SECRET_KEY`: Application secret key
- `DEBUG`: Set to True for development

## Contributing
Pull requests are welcome. For major changes, please open an issue first.

## License
[MIT](https://choosealicense.com/licenses/mit/)