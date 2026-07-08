# Event Management System Backend

A RESTful Event Management System built with **Django**, **Django REST Framework**, and **JWT Authentication**. The system allows users to register, authenticate, create and manage events, register for events, track attendance, and receive notifications.

---

## Features

- User Registration
- JWT Authentication (Login & Refresh Token)
- Event Management (CRUD)
- Event Registration
- Attendance Tracking
- Notifications
- Django Admin Panel
- RESTful API
- Browsable API

---

## Technologies Used

- Python 3.13+
- Django 6.0.6
- Django REST Framework
- Simple JWT
- SQLite3

---

## Project Structure

```
Event_Management_System/
│
├── accounts/
├── events/
├── registrations/
├── notifications/
├── Event_Management_System/
├── manage.py
├── requirements.txt
└── README.md
```

---
## API Documentation

Swagger UI:

```
http://127.0.0.1:8000/swagger/
```

ReDoc:

```
http://127.0.0.1:8000/redoc/
```

## Installation

### Clone the repository

```bash
git clone <repository-url>
cd Event_Management_System
```

### Create a virtual environment

Windows

```bash
python -m venv env
```

Activate

```bash
env\Scripts\activate
```

Linux/macOS

```bash
python3 -m venv env
source env/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## Create Superuser

```bash
python manage.py createsuperuser
```

---

## Run the Server

```bash
python manage.py runserver
```

Server will start at

```
http://127.0.0.1:8000/
```

---

# Authentication

This project uses **JWT Authentication**.

### Login

```
POST /api/auth/login/
```

Request

```json
{
    "username": "your_username",
    "password": "your_password"
}
```

Response

```json
{
    "refresh": "your_refresh_token",
    "access": "your_access_token"
}
```

---

### Refresh Access Token

```
POST /api/auth/refresh/
```

Request

```json
{
    "refresh": "your_refresh_token"
}
```

---

## Authorization

Include the access token in every protected request.

```
Authorization: Bearer <access_token>
```

Example

```
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
```

---

# API Endpoints

## Authentication

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/api/auth/register/` | Register a user |
| POST | `/api/auth/login/` | Login |
| POST | `/api/auth/refresh/` | Refresh access token |

---

## Events

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/events/` | List all events |
| POST | `/api/events/` | Create event |
| GET | `/api/events/<id>/` | Retrieve event |
| PUT | `/api/events/<id>/` | Update event |
| DELETE | `/api/events/<id>/` | Delete event |

---

## Registrations

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/registrations/` | List registrations |
| POST | `/api/registrations/` | Register for event |
| GET | `/api/registrations/<id>/` | Retrieve registration |
| PUT | `/api/registrations/<id>/` | Update registration |
| DELETE | `/api/registrations/<id>/` | Cancel registration |

---

## Attendance

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/registrations/attendance/` | List attendance |
| POST | `/api/registrations/attendance/` | Create attendance record |
| PUT | `/api/registrations/attendance/<id>/` | Update attendance |

---

## Notifications

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/notifications/` | List notifications |
| POST | `/api/notifications/` | Create notification |
| PUT | `/api/notifications/<id>/` | Mark as read |
| DELETE | `/api/notifications/<id>/` | Delete notification |

---

## Admin Panel

```
http://127.0.0.1:8000/admin/
```

Login using the superuser account created with:

```bash
python manage.py createsuperuser
```

---

## API Browsable Interface

```
http://127.0.0.1:8000/api/events/

http://127.0.0.1:8000/api/registrations/

http://127.0.0.1:8000/api/notifications/
```

---

## Requirements

```
asgiref==3.11.1
Django==6.0.6
djangorestframework==3.17.1
djangorestframework_simplejwt==5.5.1
PyJWT==2.13.0
sqlparse==0.5.5
tzdata==2026.2
```

---

## Future Improvements

- Email notifications
- Event categories
- Event search and filtering
- Event image uploads
- QR Code check-in
- Event analytics dashboard
- Role-based permissions (Admin, Organizer, Attendee)
- Payment integration
- Event capacity management

---

## Author

**David Agema**

Backend Developer

Built with Django REST Framework and JWT Authentication.