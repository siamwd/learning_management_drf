🚀 Django LMS (Learning Management System)

> A modern, RESTful Learning Management System backend built with Django and Django REST Framework — JWT authentication, role-based access (students & teachers), course management, enrollments, and protected APIs.
🔎 Project Overview

This repository contains the backend for a Learning Management System (LMS) implemented with Django and Django REST Framework. It exposes secure, versioned REST APIs for user registration, authentication (JWT), profile management, course CRUD, enrollment workflows, and role-based access control for Students and Teachers.
✨ Features

- ✅ User Registration & Login
- ✅ JWT Authentication (access & refresh tokens)
- ✅ Role-based Users: `Student` & `Teacher`
- ✅ Course Management (CRUD)
- ✅ Enrollment System (students enroll in courses)
- ✅ Protected APIs with permission checks
- ✅ Profile Management (view/update)
- ✅ Full CRUD operations for resources
- ✅ API-tested with Postman

🛠️ Tech Stack

- Python 3.10+
- Django 4.x
- Django REST Framework
- djangorestframework-simplejwt (JWT)
- MySQL (production DB)
- Git & GitHub
- Postman (API testing)

📦 Installation & Setup

Clone the repository:

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd auth_project
```

Create and activate a virtual environment (Windows PowerShell shown):

```powershell
python -m venv venv
.\\venv\\Scripts\\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
``

## 🛢️ Database Configuration (MySQL)

1. Install MySQL and create a database and user:

```sql
CREATE DATABASE lms_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'lms_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON lms_db.* TO 'lms_user'@'localhost';
FLUSH PRIVILEGES;
```

2. Update `auth_project/settings.py` DATABASES section:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'lms_db',
        'USER': 'lms_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
        'OPTIONS': {'init_command': "SET sql_mode='STRICT_TRANS_TABLES'"},
    }
}
```

Tip: Use environment variables or a `.env` file (with `django-environ`) for secrets in production.

## 🏗️ Run Migrations

Create migrations and apply them:

```bash
python manage.py makemigrations
python manage.py migrate
```

Create a superuser:

```bash
python manage.py createsuperuser
```

## ▶️ Run Development Server

```bash
python manage.py runserver
```

Server will be available at `http://127.0.0.1:8000/`.

## 📡 API Endpoints (Examples)

Base URL: `http://127.0.0.1:8000/api/`

- POST `/api/auth/register/` — Register a new user
- POST `/api/auth/login/` — Obtain JWT tokens (access & refresh)
- POST `/api/auth/token/refresh/` — Refresh access token
- GET `/api/users/me/` — Get current user's profile (requires auth)
- PUT `/api/users/me/` — Update profile (requires auth)
- GET `/api/courses/` — List courses
- POST `/api/courses/` — Create a course (teacher only)
- GET `/api/courses/{id}/` — Retrieve course details
- PUT `/api/courses/{id}/` — Update a course (teacher or owner)
- DELETE `/api/courses/{id}/` — Delete a course (teacher or owner)
- POST `/api/courses/{id}/enroll/` — Enroll current student in course

Example curl (login):

```bash
curl -X POST http://127.0.0.1:8000/api/auth/login/ \
  -H 'Content-Type: application/json' \
  -d '{"username":"student1","password":"password123"}'
```

Response (example):

```json
{
  "refresh": "<refresh_token>",
  "access": "<access_token>"
}
```

## 🔐 JWT Authentication Usage

After obtaining an `access` token include it in requests' `Authorization` header:

```
Authorization: Bearer <access_token>
```

Example protected request:

```bash
curl -H "Authorization: Bearer <access_token>" http://127.0.0.1:8000/api/users/me/
```

## 🗂️ Folder Structure

auth_project/
├─ auth_app/
│  ├─ migrations/
│  ├─ admin.py
│  ├─ apps.py
│  ├─ models.py
│  ├─ serializers.py
│  ├─ urls.py
│  └─ views.py
├─ auth_project/
│  ├─ settings.py
│  ├─ urls.py
│  ├─ wsgi.py
│  └─ asgi.py
├─ templates/
└─ manage.py
└─ requirments.txt

## 🚧 Future Improvements

- Add email verification & password reset flows
- Improve rate limiting & throttling
- Add API versioning (v1, v2)
- Implement search & filtering for courses
- Add automated tests (unit & integration)
- CI/CD pipeline + Docker and Kubernetes manifests
- Frontend client (React / Vue) with live integration

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repo
2. Create a feature branch: `git checkout -b feat/your-feature`
3. Commit your changes: `git commit -m "feat: add ..."`
4. Push to your branch: `git push origin feat/your-feature`
5. Open a Pull Request

Please open issues for bugs or feature requests and include clear reproduction steps.



Made with using Django & DRF — Happy building! ✨
