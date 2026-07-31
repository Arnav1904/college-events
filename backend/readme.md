# College Events Management System - Backend

A RESTful backend API for a College Events Management System built using **FastAPI**, **SQLAlchemy**, **PostgreSQL**, and **JWT Authentication**.

The system allows college clubs to manage events securely while providing a public interface to discover upcoming events.

---

# Features

## Authentication

- JWT Authentication
- Secure password hashing using Passlib (bcrypt)
- OAuth2 Password Flow
- Swagger UI authentication support

---

## Event Management

Authenticated clubs can:

- Create events
- Edit their own events
- Delete (soft delete) their own events
- View all active events

Business rules implemented:

- Only the event owner can modify an event.
- Past events cannot be edited.
- Deleted events are hidden instead of permanently removed.

---

## Dashboard

Each club has a personalized dashboard showing:

- Club name
- Total events
- Upcoming events
- Today's events
- Past events
- Immediate next event
- Grouped event listing (Today / Upcoming / Past)

---

## Event Discovery

Public event discovery includes:

- Today
- Upcoming
- Past

Supports searching by:

- Event name
- Club name

---

## Seed Data

A reusable seed script populates the database with:

- Multiple clubs
- Realistic events
- Past events
- Today's events
- Upcoming events
- Sample soft-deleted event

---

# Tech Stack

- Python 3.13
- FastAPI
- SQLAlchemy
- PostgreSQL
- Alembic
- Pydantic
- JWT (python-jose)
- Passlib
- Uvicorn

---

# Project Structure

backend/

```
app/
│
├── api/
│   ├── auth.py
│   ├── dashboard.py
│   └── events.py
│
├── core/
│   ├── config.py
│   ├── database.py
│   └── security.py
│
├── dependencies/
│   └── auth.py
│
├── models/
│   ├── club.py
│   └── event.py
│
├── schemas/
│   ├── auth.py
│   ├── dashboard.py
│   └── event.py
│
├── services/
│   ├── auth_service.py
│   ├── dashboard_service.py
│   ├── event_service.py
│   ├── event_utils.py
│   └── club_service.py
│
└── main.py

scripts/
└── seed_data.py

alembic/

requirements.txt
.env
README.md
```

---

# Installation

## Clone the repository

```bash
git clone <repository-url>
cd backend
```

---

## Create a virtual environment

```bash
python -m venv venv
```

---

## Activate the virtual environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

## Install dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file.

Example:

```env
DATABASE_URL=postgresql://postgres:<password>@localhost:5432/college_events

SECRET_KEY=your-secret-key

ACCESS_TOKEN_EXPIRE_MINUTES=60
```

---

# Database Setup

Run migrations:

```bash
alembic upgrade head
```

---

# Seed Database

Populate sample clubs and events:

```bash
python -m scripts.seed_data
```

The script is safe to run multiple times and skips duplicate records.

---

# Running the Server

```bash
uvicorn app.main:app --reload
```

Server:

```
http://127.0.0.1:8000
```

Swagger:

```
http://127.0.0.1:8000/docs
```

---

# Authentication

Swagger uses OAuth2 Password Flow.

Example credentials:

| Username | Password |
|----------|----------|
| ieee | ieee123 |

*(Other clubs use the passwords assigned when they were created.)*

---

# API Endpoints

## Authentication

| Method | Endpoint |
|---------|----------|
| POST | /auth/login |

---

## Events

| Method | Endpoint |
|---------|----------|
| GET | /events |
| GET | /events/{id} |
| POST | /events |
| PUT | /events/{id} |
| DELETE | /events/{id} |
| GET | /events/discover |

---

## Dashboard

| Method | Endpoint |
|---------|----------|
| GET | /dashboard/summary |
| GET | /dashboard/my-events |

---

# Business Rules

- JWT authentication required for protected endpoints.
- Clubs can only edit or delete their own events.
- Past events cannot be edited.
- Events are soft deleted.
- Search supports event name and club name.
- Dashboard statistics update dynamically.

---

# Future Enhancements

- React frontend
- Event image uploads
- Email notifications
- Event registration tracking
- Club profile management
- Admin panel
- Role-based access control
- Pagination
- Event categories
- Calendar integration

---

# Backend Status

**Version:** 1.0

Status:

Complete

All core backend functionality has been implemented and tested.