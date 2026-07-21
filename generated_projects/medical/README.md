Medical Management System

This project is a medical management system built using FastAPI and PostgreSQL. It provides APIs to manage patients, doctors, appointments, and medical records.

Project Structure:
- app/config.py: Configuration settings for the application.
- app/database.py: Database connection and session management.
- app/models/: Contains the database models for patients, doctors, appointments, and medical records.
- app/schemas/: Contains Pydantic schemas for data validation and serialization.
- app/routers/: Contains the API routers for patients, doctors, appointments, and medical records.
- app/main.py: The main FastAPI application entry point.

Tech Stack:
- FastAPI: A modern, fast (high-performance), web framework for building APIs with Python 3.7+ based on standard Python type hints.
- PostgreSQL: A powerful, open-source object-relational database system.

Getting Started:
1. Clone the repository.
2. Install dependencies using `pip install -r requirements.txt`.
3. Set up the PostgreSQL database and update the connection string in `app/config.py`.
4. Run the application using `uvicorn app.main:app --reload`.

API Endpoints:
- Patients: CRUD operations for managing patient records.
- Doctors: CRUD operations for managing doctor records.
- Appointments: CRUD operations for managing appointments.
- Medical Records: CRUD operations for managing medical records.

Contributing:
Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.

License:
This project is licensed under the MIT License. See the LICENSE file for details.