# Notes App — Backend

A RESTful API built with **FastAPI** for managing personal notes and user authentication. This project was developed as the practical demo for a backend development workshop, demonstrating how to build and deploy a backend application using modern Python technologies.

## 🚀 Live API

- **API:** [Backend URL](https://bootcamp-demo-backend-72aw.onrender.com/)
- **API Documentation (Swagger):** [API Docs](https://bootcamp-demo-backend-72aw.onrender.com//docs)
- **Frontend:** [Live Application](https://notes-app-demo55.vercel.app/)

## ✨ Features

### Authentication
- User registration and login.
- JWT-based authentication.
- Secure HTTP-only cookie authentication.
- Logout functionality.
- Retrieve the currently authenticated user.

### Notes Management
- Create new notes.
- Retrieve all notes.
- Retrieve a specific note by ID.
- Update existing notes.
- Delete individual notes.
- Delete all notes.
- Filter notes.

## 🛠️ Tech Stack

- **Python** — Programming language.
- **FastAPI** — Web framework.
- **SQLAlchemy** — ORM and database interaction.
- **PostgreSQL** — Relational database.
- **Neon** — Serverless PostgreSQL hosting.
- **Pydantic** — Data validation and serialization.
- **JWT** — Authentication.
- **uv** — Python package and project manager.

## 📁 Project Structure

```text
backend/
├── config/
│   ├── hash.py
│   ├── settings.py
│   └── db.py  
├── controllers/
├── dependencies/
├── models/
├── routes/
├── schemas/
├── main.py
├── pyproject.toml
├── uv.lock
└── README.md
```

## ⚙️ Getting Started

### Prerequisites

- Python 3.12+
- uv
- PostgreSQL database

### 1. Clone the repository

```bash
git clone https://github.com/Abderrahmane868/bootcamp_demo_backend
cd bootcamp_demo_backend
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the project root based on the provided example.


### 4. Run the development server

```bash
uv run fastapi dev main.py
```

The API will be available at:

```text
http://localhost:8000
```

## 📚 API Documentation

FastAPI automatically generates interactive API documentation.

| Documentation | URL |
|---|---|
| Swagger UI | `http://localhost:8000/docs` |
| ReDoc | `http://localhost:8000/redoc` |


## 🔐 Authentication

The application uses JWT authentication with HTTP-only cookies.

Protected endpoints require a valid authentication cookie. Users can register, log in, retrieve their account information, and log out.

## ☁️  Deployment

The backend is deployed on **Render**, with **Neon** providing the PostgreSQL database.

```text
Frontend (Vercel)
       |
       | HTTP Requests
       v
Backend (Render)
       |
       | PostgreSQL Connection
       v
Database (Neon)
```

## 🎯 Workshop Context

This project was developed as a practical demonstration for a backend development workshop, putting concepts such as REST APIs, HTTP methods, request validation, database integration, authentication, and deployment into practice.

---

Developed as a learning project.
