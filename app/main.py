from app.database import engine, Base
from app import models
from fastapi import FastAPI
from app.routes import students

# Create FastAPI application
app = FastAPI(
    title="Student Management API",
    description="REST API built using Python and FastAPI",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {
        "message": "Welcome to Student Management API",
        "status": "Application is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


# Register student routes
app.include_router(students.router)
