# Djangobnb Backend

A Django-based backend for the Djangobnb platform, containerized with Docker and orchestrated using Docker Compose.

## Tech Stack

* Python 3.12
* Django
* Django REST Framework
* PostgreSQL
* Gunicorn
* Daphne
* Nginx
* Docker
* Docker Compose

---

## Prerequisites

Before getting started, ensure you have:

* Docker Desktop installed and running
* Docker Compose available
* Git installed

Verify installation:

```bash
docker --version
docker compose version
```

---

## Project Structure

```text
djangobnb_backend/
├── Dockerfile
├── entrypoint.sh
├── manage.py
├── requirements.txt
├── docker-compose.yml
├── docker-compose.dev.yml
├── docker-compose.prod.yml
├── nginx/
│   ├── Dockerfile
│   └── nginx.conf
├── djangobnb_backend/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── apps/
```

---

## Environment Variables

Create a `.env` file in the project root.

Example:

```env
DEBUG=True

SECRET_KEY=your-secret-key

SQL_ENGINE=django.db.backends.postgresql
SQL_DATABASE=djangobnb
SQL_USER=postgresuser
SQL_PASSWORD=postgrespassword
SQL_HOST=db
SQL_PORT=5432
```

Adjust values as needed.

---

# Development Setup

## Build and Start

```bash
docker compose \
  -f docker-compose.yml \
  -f docker-compose.dev.yml \
  up --build
```

The application will be available at:

```text
http://localhost:8000
```

---

## Stop Containers

```bash
docker compose down
```

---

## Stop and Remove Volumes

```bash
docker compose down -v
```

---

## Rebuild Containers

```bash
docker compose \
  -f docker-compose.yml \
  -f docker-compose.dev.yml \
  up --build
```

---

# Production Setup

## Build and Start

```bash
docker compose \
  -f docker-compose.yml \
  -f docker-compose.prod.yml \
  up --build -d
```

The application will be served through Nginx.

Default entry point:

```text
http://localhost
```

---

## Stop Production Services

```bash
docker compose \
  -f docker-compose.yml \
  -f docker-compose.prod.yml \
  down
```

---

# Database Migrations

Apply migrations manually:

```bash
docker compose exec web python manage.py migrate
```

Create migrations:

```bash
docker compose exec web python manage.py makemigrations
```

---

# Create Superuser

```bash
docker compose exec web python manage.py createsuperuser
```

---

# Open Django Shell

```bash
docker compose exec web python manage.py shell
```

---

# Collect Static Files

```bash
docker compose exec web python manage.py collectstatic --noinput
```

---

# Useful Docker Commands

View running containers:

```bash
docker ps
```

View logs:

```bash
docker compose logs
```

Follow logs:

```bash
docker compose logs -f
```

Access a container shell:

```bash
docker compose exec web sh
```

---

# Services

## Web

Runs the Django application.

Development:

```text
runserver
```

Production:

```text
gunicorn
```

---

## ASGI

Runs Django ASGI services and WebSocket support using Daphne.

---

## PostgreSQL

Primary database service.

Persistent data is stored in a Docker volume.

---

## Nginx

Production reverse proxy responsible for:

* HTTP routing
* WebSocket routing
* Media file serving

---

# Volumes

## postgres_data

Stores PostgreSQL data persistently.

## media_volume

Stores user-uploaded media files.

---

# Common Issues

## Containers Exit Immediately

Inspect logs:

```bash
docker compose logs web
```

Ensure:

* Environment variables are configured correctly.
* Database settings are valid.
* The startup command is present in the active compose configuration.

---

## Database Connection Errors

Verify PostgreSQL is running:

```bash
docker compose ps
```

Check database logs:

```bash
docker compose logs db
```

---

## Clean Rebuild

Remove containers, networks, and volumes:

```bash
docker compose down -v
```

Rebuild:

```bash
docker compose \
  -f docker-compose.yml \
  -f docker-compose.dev.yml \
  up --build
```

---

# License

This project is provided for educational and development purposes.
