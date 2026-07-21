# Rudra - Hotel Management App

Rudra is a simple hotel management application built using FastAPI and PostgreSQL. It provides functionalities to manage hotels, rooms, bookings, and user information.

## Project Structure

The project is structured as follows:

- **app/config.py**: Configuration settings for the application.
- **app/database.py**: Database connection and session management.
- **app/models.py**: SQLAlchemy models for the database.
- **app/schemas.py**: Pydantic schemas for API request and response validation.
- **app/routers/**: Contains various routers for handling different API endpoints.
  - **hotels.py**: Handles hotel-related endpoints.
  - **rooms.py**: Handles room-related endpoints.
  - **bookings.py**: Handles booking-related endpoints.
  - **users.py**: Handles user-related endpoints.
- **app/main.py**: Entry point of the application.

## Setup Instructions

1. **Clone the repository:**

   ```bash
   git clone https://github.com/yourusername/rudra.git
   cd rudra
   ```

2. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**

   Copy the `.env.example` file to `.env` and update the necessary environment variables.

   ```bash
   cp .env.example .env
   ```

4. **Run the application:**

   ```bash
   uvicorn app.main:app --reload
   ```

## API Endpoints

### Hotels

- **GET /hotels/**: Retrieve a list of hotels.
- **POST /hotels/**: Create a new hotel.
- **GET /hotels/{hotel_id}**: Retrieve details of a specific hotel.
- **PUT /hotels/{hotel_id}**: Update details of a specific hotel.
- **DELETE /hotels/{hotel_id}**: Delete a specific hotel.

### Rooms

- **GET /rooms/**: Retrieve a list of rooms.
- **POST /rooms/**: Create a new room.
- **GET /rooms/{room_id}**: Retrieve details of a specific room.
- **PUT /rooms/{room_id}**: Update details of a specific room.
- **DELETE /rooms/{room_id}**: Delete a specific room.

### Bookings

- **GET /bookings/**: Retrieve a list of bookings.
- **POST /bookings/**: Create a new booking.
- **GET /bookings/{booking_id}**: Retrieve details of a specific booking.
- **PUT /bookings/{booking_id}**: Update details of a specific booking.
- **DELETE /bookings/{booking_id}**: Delete a specific booking.

### Users

- **GET /users/**: Retrieve a list of users.
- **POST /users/**: Create a new user.
- **GET /users/{user_id}**: Retrieve details of a specific user.
- **PUT /users/{user_id}**: Update details of a specific user.
- **DELETE /users/{user_id}**: Delete a specific user.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any bugs or feature requests.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.

## Contact

For any questions or inquiries, please contact [Your Name] at [Your Email].