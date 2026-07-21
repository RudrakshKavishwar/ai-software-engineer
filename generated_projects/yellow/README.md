# Yellow Snake Game

## Overview

Yellow is a simple snake game built using FastAPI and PostgreSQL. The project follows a modular structure to ensure scalability and maintainability.

## Project Structure

- **requirements.txt**: Lists all the dependencies required for the project.
- **app/models/__init__.py**: Initializes the models package.
- **app/models/game.py**: Contains the Game model for database interactions.
- **app/schemas/__init__.py**: Initializes the schemas package.
- **app/schemas/game.py**: Defines the Pydantic schemas for the Game model.
- **app/api/__init__.py**: Initializes the API package.
- **app/api/endpoints.py**: Contains the API endpoints for the snake game.
- **tests/test_api.py**: Includes unit tests for the API endpoints.
- **app/main.py**: The main entry point for the FastAPI application.

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/yourusername/yellow.git
   ```
2. Navigate to the project directory:
   ```
   cd yellow
   ```
3. Install the dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Set up the PostgreSQL database and update the connection string in the configuration.

## Running the Application

To start the FastAPI server, run:
```
uvicorn app.main:app --reload
```

## API Endpoints

- **GET /games**: Retrieve all games.
- **GET /games/{game_id}**: Retrieve a specific game by ID.
- **POST /games**: Create a new game.
- **PUT /games/{game_id}**: Update an existing game.
- **DELETE /games/{game_id}**: Delete a game by ID.

## Testing

To run the unit tests, use:
```
pytest tests/test_api.py
```

## Contributing

Contributions are welcome! Please fork the repository and submit a pull request with your changes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.