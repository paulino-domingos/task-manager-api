# Task Manager API

A professional REST API built with Django REST Framework and JWT authentication.

## Tech Stack

- **Backend** — Python 3.14, Django 6.0
- **API** — Django REST Framework
- **Authentication** — JWT (SimpleJWT)
- **Documentation** — Swagger (drf-spectacular)
- **Database** — SQLite

## Features

- Full CRUD for tasks
- JWT authentication (login and refresh token)
- Filter tasks by status and priority
- Search tasks by title and description
- Order tasks by date, priority or due date
- Task summary endpoint
- Swagger documentation

## API Endpoints

POST   /api/auth/login/     → get JWT token
POST   /api/auth/refresh/   → refresh token
GET    /api/tasks/          → list tasks
POST   /api/tasks/          → create task
GET    /api/tasks/{id}/     → get task
PUT    /api/tasks/{id}/     → update task
DELETE /api/tasks/{id}/     → delete task
GET    /api/tasks/summary/  → tasks summary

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

## Author

**Paulino Domingos**
- GitHub: [@paulino-domingos](https://github.com/paulino-domingos)
- LinkedIn: [Paulino Domingos](https://www.linkedin.com/in/paulino-domingos-aa110532b/)