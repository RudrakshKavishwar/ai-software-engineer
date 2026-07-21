# Hospital Management System

## Overview
A comprehensive Hospital Management System built with Python and FastAPI. The system manages patients, doctors, and appointments with a clean API interface.

## Project Structure
```
app/
├── api/
│   ├── patients.py
│   ├── doctors.py
│   ├── appointments.py
├── database/
│   └── database.py
├── models/
│   ├── patient.py
│   ├── doctor.py
│   ├── appointment.py
├── schemas/
│   ├── patient.py
│   ├── doctor.py
│   ├── appointment.py
├── services/
│   ├── patient_service.py
│   ├── doctor_service.py
│   ├── appointment_service.py
└── main.py
```

## Features
- Patient management (CRUD operations)
- Doctor management (CRUD operations)
- Appointment scheduling
- RESTful API endpoints
- Database integration

## Installation
1. Clone the repository
2. Create and activate a virtual environment
3. Install dependencies: `pip install -r requirements.txt`
4. Configure database connection in `app/database/database.py`
5. Run the application: `python -m app.main`

## API Documentation
After starting the application, access the interactive API documentation at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Dependencies
- FastAPI
- SQLAlchemy
- Pydantic
- Uvicorn

## Contributing
Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

## License
MIT