# Task Manager API

A professional REST API built with Django REST Framework, JWT authentication and Swagger documentation.

## Tech Stack

- **Backend** — Python 3.14, Django 6.0
- **API** — Django REST Framework
- **Authentication** — JWT (SimpleJWT)
- **Documentation** — Swagger (drf-spectacular)
- **Database** — SQLite

## Features

- User registration with automatic JWT token generation
- JWT authentication (login and refresh token)
- User profile endpoint
- Full CRUD for tasks
- Filter tasks by status and priority
- Search tasks by title and description
- Order tasks by date, priority or due date
- Task summary endpoint
- Swagger documentation

## API Endpoints

### Authentication

POST /api/auth/register/ → create account + get tokens
POST /api/auth/login/    → get JWT tokens
POST /api/auth/refresh/  → refresh access token
GET  /api/auth/me/       → get current user profile

### Tasks

GET    /api/tasks/          → list tasks
POST   /api/tasks/          → create task
GET    /api/tasks/{id}/     → get task
PUT    /api/tasks/{id}/     → update task
PATCH  /api/tasks/{id}/     → partial update
DELETE /api/tasks/{id}/     → delete task
GET    /api/tasks/summary/  → tasks summary

### Query Parameters

?status=pending         → filter by status
?priority=high          → filter by priority
?search=react           → search by title or description
?ordering=-created_at   → order by date descending

## Installation

1. Clone the repository
```bash
git clone https://github.com/paulino-domingos/task-manager-api.git
cd task-manager-api
```

2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Run migrations
```bash
python manage.py migrate
```

5. Create superuser
```bash
python manage.py createsuperuser
```

6. Run server
```bash
python manage.py runserver
```

7. Open Swagger docs

http://127.0.0.1:8000/swagger/

## Usage

1. Register at `POST /api/auth/register/`
2. Copy the `access` token from the response
3. Click **Authorize** in Swagger
4. Paste the token and start using the API!

## Author

**Paulino Domingos**
- GitHub: [@paulino-domingos](https://github.com/paulino-domingos)
- LinkedIn: [Paulino Domingos](https://www.linkedin.com/in/paulino-domingos-aa110532b/)
- Stack: Python · Django · REST API · JWT · Swagger