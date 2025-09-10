# TaskManager – Flask REST API

A minimal, production-ready task manager exposing CRUD endpoints.

## Features
- RESTful API for tasks
- SQLite for development, Postgres ready
- Docker support
- Unit tests with pytest
- CORS enabled

## Local Setup

1. Clone repo
2. Create virtualenv:  
   `python -m venv venv && source venv/bin/activate`
3. Install deps:  
   `pip install -r requirements.txt`
4. Run:  
   `flask run --host=0.0.0.0 --port=8080`

Visit: http://localhost:8080/health

## Docker

Build:  
`docker build -t taskmanager .`

Run:  
`docker run -p 8080:8080 taskmanager`

## Tests

`pytest -q`

## API

GET    /api/v1/tasks  
POST   /api/v1/tasks  
GET    /api/v1/tasks/{id}  
PUT    /api/v1/tasks/{id}  
DELETE /api/v1/tasks/{id}

Query params: `?done=true|false`
```