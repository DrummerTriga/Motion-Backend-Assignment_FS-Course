## About the Project

Date: December 2025

This project is the backend API for a social network application, developed as part of a Full Stack course. Built with **Django REST Framework** and **PostgreSQL**, it provides secure JWT authentication, user registration, post management, friend management, and user profile management.

The API is **Docker-ready** for easy deployment and connects seamlessly with the frontend built in React + Vite.

## Features

- JWT authentication system with `djangorestframework-simplejwt`
- Create, view, and manage posts
- Add and follow friends
- Manage user profiles
- Swagger API documentation with `drf-yasg`
- Dockerized for easy deployment
- Linting and code style with `flake8`

## Technologies Used

- Python 3.14
- Django 6.0
- Django REST Framework 3.16.1
- PostgreSQL
- drf-yasg (Swagger API docs)
- djangorestframework-simplejwt (JWT authentication)
- Gunicorn (production server)
- Docker & docker-compose
- flake8 (linting)

## Getting Started

### Prerequisites

Make sure you have installed:

- Docker & Docker Compose
- Python 3.14 (if running without Docker)

### Installation (Docker)

1. Clone the repository:

```bash
git clone <your-backend-repo-url>
cd <project-folder>
```

2. Build and start the containers:

   docker-compose up --build

3. The backend API will be available at:

   http://localhost:8000

4. Swagger API docs:

   http://localhost:8000/swagger/

Running without Docker

1. Install dependencies from requirements.yml:

   pip install -r requirements.txt

2. Apply migrations:

   python manage.py migrate

3. Create a superuser (optional):

   python manage.py createsuperuser

4. Start the server:

   python manage.py runserver

5. The backend API will be available at:

   http://127.0.0.1:8000/

Environment Variables

DJANGO_SECRET_KEY - Django secret key;
DJANGO_DEBUG - True/False for debug mode;
DATABASE_NAME - PostgreSQL database name;
DATABASE_USER - PostgreSQL user;
DATABASE_PASSWORD - PostgreSQL password;
DATABASE_HOST - Database host (e.g., db);
DATABASE_PORT - Database port (default: 5432).

Thanks for both visitig my profile and exploring my experiences during the Full Stack Development Course!

- Gil
