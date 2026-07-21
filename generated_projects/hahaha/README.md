hahaha - Office Management System
==================================

Overview
--------
The hahaha Office Management System is designed to streamline office operations by managing users, departments, and tasks efficiently. Built using FastAPI and PostgreSQL, the system provides a robust API for handling various office management tasks.

Tech Stack
----------
- **Backend Framework**: FastAPI
- **Database**: PostgreSQL

Project Structure
-----------------
```
app/
├── models/
│   ├── __init__.py
│   ├── user.py
│   ├── department.py
│   └── task.py
├── schemas/
│   ├── __init__.py
│   ├── user.py
│   ├── department.py
│   └── task.py
├── routers/
│   ├── __init__.py
│   ├── user.py
│   ├── department.py
│   └── task.py
├── main.py
requirements.txt
```

Features
--------
1. **User Management**: CRUD operations for managing user accounts.
2. **Department Management**: CRUD operations for managing departments.
3. **Task Management**: CRUD operations for managing tasks assigned to users.

Setup Instructions
------------------
1. Clone the repository:
   ```
   git clone <repo_url>
   cd hahaha
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Set up PostgreSQL database and update the connection string in `main.py`.

4. Run the application:
   ```
   uvicorn app.main:app --reload
   ```

API Endpoints
-------------
- **Users**: `/api/users`
- **Departments**: `/api/departments`
- **Tasks**: `/api/tasks`

Contributing
------------
Contributions are welcome! Please fork the repository and submit a pull request.

License
-------
MIT License. See LICENSE for more details.

Contact
-------
For any questions or support, please contact <your_email>.