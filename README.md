# Student Management REST API

A containerized RESTful API built using **Python, FastAPI, PostgreSQL, and SQLAlchemy**, deployed on **AWS EC2** with **Docker, Nginx, and HTTPS**.

This project demonstrates backend API development, database integration, containerization, and cloud deployment.

## Project Overview

The Student Management API provides CRUD (Create, Read, Update, Delete) operations for managing student records.

PostgreSQL provides persistent data storage, SQLAlchemy handles database interactions, and FastAPI exposes REST endpoints.

The application was deployed on an AWS EC2 Ubuntu server using Docker Compose, with Nginx configured as a reverse proxy and Let's Encrypt providing HTTPS.

## Technologies Used

| Category | Technologies |
|---|---|
| Language | Python |
| Backend | FastAPI, Uvicorn |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Validation | Pydantic |
| Database Driver | Psycopg |
| Containerization | Docker, Docker Compose |
| Cloud | AWS EC2, Ubuntu |
| Web Server | Nginx |
| Security | HTTPS, Let's Encrypt |
| Version Control | Git, GitHub |

## Features

- Create student records
- Retrieve all students
- Retrieve individual students by ID
- Update student information
- Delete student records
- PostgreSQL database integration
- SQLAlchemy ORM
- Pydantic request and response validation
- Environment variable configuration
- Docker containerization
- Persistent PostgreSQL storage using Docker volumes
- AWS EC2 deployment
- Nginx reverse proxy configuration
- HTTPS configuration using Let's Encrypt
- Interactive API documentation using Swagger UI

## Architecture

The application uses the following architecture:

```text
                 Client / Browser
                        |
                        | HTTPS
                        v
                  AWS EC2 Server
                        |
                        v
                       Nginx
                  (Reverse Proxy)
                        |
                        v
                 FastAPI Container
                        |
                        v
               PostgreSQL Container
                        |
                        v
                 Docker Volume
```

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
├── .dockerignore
├── .gitignore
├── .env.example
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Local Installation and Setup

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

Create a `.env` file in the project root.

For a locally installed PostgreSQL database:

```env
DATABASE_URL=postgresql+psycopg://USERNAME:PASSWORD@localhost:5432/student_db
```

Replace the placeholders with your PostgreSQL credentials.

### 5. Create the PostgreSQL database

```bash
createdb student_db
```

### 6. Run the application

```bash
python -m uvicorn app.main:app --reload
```

The application will be available at:

```text
http://127.0.0.1:8000
```

## Docker Setup

Docker and Docker Compose can be used to run the API and PostgreSQL database in containers.

Configure the environment variables required by `docker-compose.yml` and the API, then run:

```bash
docker compose up --build -d
```

Check running containers:

```bash
docker compose ps
```

View application logs:

```bash
docker compose logs
```

Stop the containers:

```bash
docker compose down
```

The PostgreSQL named volume preserves database data when containers are stopped and removed. Avoid `docker compose down -v` unless you intend to delete that volume.

## AWS Deployment

The application was deployed to an AWS EC2 Ubuntu instance.

Deployment steps included:

1. Launching and configuring an EC2 instance.
2. Installing Docker, Docker Compose, and Git.
3. Cloning the GitHub repository.
4. Configuring production environment variables.
5. Running the API and PostgreSQL using Docker Compose.
6. Restricting direct external access to the API and database.
7. Installing and configuring Nginx as a reverse proxy.
8. Configuring HTTPS using a Let's Encrypt IP-address certificate.
9. Testing the deployed API and CRUD operations.

The EC2 deployment was used as a learning exercise and is not intended to remain permanently online.

## Nginx and HTTPS

Nginx was configured to:

- Accept incoming HTTP and HTTPS requests.
- Forward application requests to the FastAPI service.
- Serve Let's Encrypt certificate verification files.
- Redirect HTTP requests to HTTPS.

Let's Encrypt was used to obtain an HTTPS certificate for the EC2 public IP address.

## API Documentation

FastAPI automatically generates interactive API documentation.

When running locally, access:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/students/` | Create a student |
| GET | `/students/` | Retrieve all students |
| GET | `/students/{student_id}` | Retrieve a student by ID |
| PUT | `/students/{student_id}` | Update a student |
| DELETE | `/students/{student_id}` | Delete a student |

## Testing

The deployed API was manually tested using Swagger UI.

The following operations were successfully verified:

- Creating student records.
- Retrieving student records.
- Updating existing student records.
- Deleting student records.
- Database connectivity and persistence.
- HTTPS connectivity through Nginx.

## Future Improvements

- JWT authentication and authorization.
- Automated unit and integration testing.
- API pagination and filtering.
- CI/CD pipeline integration.
- Improved logging and monitoring.

## Author

**Sandesh**

GitHub: https://github.com/sandesh-sandesh

