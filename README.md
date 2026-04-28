# Auth Project — Django REST API

A full-featured Django REST Framework backend implementing JWT authentication, Google OAuth2 sign-in, real-time chat via Django Channels, Celery task queue with Redis, rate limiting, Stripe payments, and more.

---

## Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Setup & Installation](#setup--installation)
- [Environment Variables](#environment-variables)
- [Running the Development Server](#running-the-development-server)
- [Running Celery Worker & Beat](#running-celery-worker--beat)
- [API Endpoints Overview](#api-endpoints-overview)
- [Database](#database)

---

## Features

- **JWT Authentication** — Register, login, logout, token refresh & blacklist via `djangorestframework-simplejwt`
- **Google OAuth2** — Sign in with Google using `django-allauth` + `dj-rest-auth`
- **Password Reset** — Email-based password reset flow
- **Real-time Chat** — WebSocket-based chat with Django Channels & Redis channel layer
- **Celery + Redis** — Async task queue; periodic email reminders via Celery Beat
- **Django Signals** - Used for update and create user profile
- **Rate Limiting** — Per-route request rate limiting backed by Redis (`django-smart-ratelimit`)
- **Stripe Payments** — Payment integration via Stripe REST API
- **PostgreSQL Support** — Optional PostgreSQL backend (SQLite used by default for development)
- **OTP / TOTP** — Two-factor authentication support via `pyotp`
- **Redis Caching** — Django cache backend wired to Redis

---

## Tech Stack

| Layer | Technology |
|---|---|
| Framework | Django 5.2 / Django REST Framework 3.16 |
| Auth | SimpleJWT, dj-rest-auth, django-allauth |
| Real-time | Django Channels 4, Daphne (ASGI) |
| Task Queue | Celery + Redis (django-celery-beat, django-celery-results) |
| Database | SQLite (dev) / PostgreSQL (prod) |
| Cache / Broker | Redis |
| Payments | Stripe |
| Email | SMTP (Gmail) |

---

## Project Structure

```
auth_project/
├── .env                   # Local secrets (never commit)
├── .env.example           # Template for required env variables
├── .gitignore
├── main/                  # Django project root
│   ├── manage.py
│   ├── requirements.txt
│   ├── db.sqlite3         # Default dev database
│   ├── main/              # Core settings & config
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   ├── wsgi.py
│   │   └── celery_for_tasks.py
│   ├── accounts/          # Auth app (register, login, Google OAuth, OTP)
│   ├── chat/              # WebSocket chat app
│   ├── CeleryRedisApp/    # Celery tasks & periodic jobs
│   ├── paymentRest/       # Stripe payment integration
│   ├── ratelimit_app/     # Rate limiting demo routes
│   ├── templates/         # HTML templates (login page etc.)
│   └── static/            # Static assets
└── .venv/                 # Virtual environment (not committed)
```

---

## Prerequisites

- Python 3.11+
- Redis (running locally on `127.0.0.1:6379`)
- (Optional) PostgreSQL — only needed if you switch the DB backend

---

## Setup & Installation

```bash
# 1. Clone the repository
git clone <repo-url>
cd auth_project

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r main/requirements.txt

# 4. Copy env template and fill in your values
cp .env.example .env

# 5. Apply migrations
cd main
python manage.py migrate

# 6. Create a superuser (optional)
python manage.py createsuperuser
```

---

## Environment Variables

Copy `.env.example` to `.env` and populate every value. See [Environment Variables](#environment-variables) section and the `.env.example` file for descriptions.

---

## Running the Development Server

```bash
# Make sure Redis is running first
redis-server

# Start the ASGI dev server (Daphne handles WebSockets)
cd main
python manage.py runserver
```

The server will be available at `http://127.0.0.1:8000/`.

---

## Running Celery Worker & Beat

Open two separate terminal tabs inside the `main/` directory:

```bash
# Worker
celery -A main.celery_for_tasks worker --loglevel=info

# Beat scheduler (periodic tasks)
celery -A main.celery_for_tasks beat --loglevel=info
```

---

## API Endpoints Overview

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/register/` | Register a new user |
| POST | `/api/v1/auth/login/` | Login (returns JWT tokens) |
| POST | `/api/v1/auth/logout/` | Logout & blacklist refresh token |
| POST | `/api/v1/auth/token/refresh/` | Refresh access token |
| POST | `/api/v1/auth/password/reset/` | Request password reset email |
| GET | `/api/v1/auth/google/` | Initiate Google OAuth2 login |
| GET | `/api/v1/auth/google/callback/` | Google OAuth2 callback |
| GET/POST | `/chat/` | WebSocket chat |
| GET/POST | `/rate/test/` | Rate limiting test endpoint |
| GET/POST | `/` (paymentRest) | Stripe payment endpoints |
| GET | `/admin/` | Django admin panel |

---

## Database

By default, the project uses **SQLite** (`main/db.sqlite3`) for development.

To switch to **PostgreSQL**, uncomment the PostgreSQL `DATABASES` block in `main/main/settings.py` and set the corresponding env variables (`DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`) in your `.env` file.
