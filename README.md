# Student Management REST API

A RESTful API built using **Python, FastAPI, PostgreSQL, and SQLAlchemy** to manage student records through CRUD operations.

## Project Overview

The Student Management API provides endpoints to create, retrieve, update, and delete student records. PostgreSQL is used for persistent data storage, while SQLAlchemy handles database interactions.

## Technologies Used

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- Psycopg
- Uvicorn
- Git and GitHub

## Features

- Create student records
- Retrieve all students
- Retrieve a student by ID
- Update student information
- Delete student records
- PostgreSQL database integration
- Environment variable configuration
- Automatic API documentation using Swagger UI

## Project Structure

```text
fastapi-student-management-api/
│
├── app/
│   ├── routes/
│   │   ├── __init__.py
│   │   └── students.py
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   └── schemas.py
│
├── .gitignore
├── .env.example
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sandesh-sandesh/fastapi-student-management-api.git
cd fastapi-student-management-api
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql+psycopg://USERNAME:PASSWORD@localhost:5432/student_db
```

Replace the username and password with your PostgreSQL credentials.

### 5. Create the PostgreSQL database

```bash
createdb student_db
```

### 6. Run the application

```bash
python -m uvicorn app.main:app --reload
```

## API Documentation

Once the application is running, access:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/students/` | Create a student |
| GET | `/students/` | Retrieve all students |
| GET | `/students/{student_id}` | Retrieve a student |
| PUT | `/students/{student_id}` | Update a student |
| DELETE | `/students/{student_id}` | Delete a student |

## Database

PostgreSQL stores student records persistently. SQLAlchemy ORM manages database operations and Pydantic schemas validate request and response data.

## Future Improvements

- Docker containerization
- AWS EC2 deployment
- Nginx reverse proxy
- HTTPS configuration
- Authentication and authorization
- Automated testing

## Author

Sandesh

GitHub: https://github.com/sandesh-sandesh