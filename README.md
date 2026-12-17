# Task Manager API

A REST API for managing tasks, built with **FastAPI**, **SQLAlchemy** and **SQLite**. It supports full CRUD, filtering and pagination, user signup and login with hashed passwords and JWT tokens, automated tests with pytest, and runs in a Docker container.

## Features

- Create, read, update and delete tasks (CRUD)
- Request and response validation with Pydantic
- Correct HTTP status codes (201, 204, 400, 401, 404, 422)
- Filter tasks by status and paginate results: `/tasks?status=done&skip=0&limit=10`
- User signup and login with Argon2 password hashing
- JWT authentication for protected routes
- Secrets kept in a `.env` file, not in the code
- 12 automated tests using pytest and FastAPI's TestClient
- Dockerized for one-command setup

## Tech Stack

Python, FastAPI, SQLAlchemy, SQLite, Pydantic, PyJWT, pwdlib (Argon2), pytest, Docker, Git and GitHub

## Project Structure

```
TaskManagerAPI/
├── app/
│   ├── main.py        # API routes
│   ├── database.py    # database connection and session
│   ├── models.py      # SQLAlchemy tables (Task, User)
│   ├── schemas.py     # Pydantic request and response models
│   ├── crud.py        # database operations
│   ├── auth.py        # password hashing and JWT logic
│   └── config.py      # loads settings from .env
├── tests/             # pytest tests
├── screenshots/
├── Dockerfile
├── requirements.txt
├── .env.example
└── README.md
```

## Getting Started

### Run locally (Windows PowerShell)

1. Clone the repository:
   ```
   git clone https://github.com/gundarapumohankumar01-afk/TaskManagerAPI.git
   cd TaskManagerAPI
   ```
2. Create and activate a virtual environment (Python 3.11 or newer):
   ```
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
3. Install the dependencies:
   ```
   python -m pip install -r requirements.txt
   ```
4. Create your `.env` file from the template:
   ```
   copy .env.example .env
   ```
   Generate a secret key and paste it as `SECRET_KEY` in `.env`:
   ```
   python -c "import secrets; print(secrets.token_hex(32))"
   ```
5. Start the server:
   ```
   python -m uvicorn app.main:app --reload
   ```
6. Open http://127.0.0.1:8000/docs to try the API.

### Run the tests

```
python -m pytest -v
```

### Run with Docker

```
docker build -t task-manager-api .
docker run -d --name task-manager -p 8000:8000 --env-file .env task-manager-api
```

The container uses its own SQLite database, so data is lost when the container is removed.

### Environment variables

| Variable | Description |
|---|---|
| `SECRET_KEY` | Key used to sign JWT tokens (required) |
| `ALGORITHM` | JWT signing algorithm (default `HS256`) |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token lifetime in minutes (default `30`) |

## API Endpoints

| Method | Endpoint | Description | Auth |
|---|---|---|---|
| GET | `/` | Welcome message | No |
| GET | `/health` | Health check | No |
| GET | `/about` | Project information | No |
| POST | `/tasks` | Create a task (201) | No |
| GET | `/tasks` | List tasks. Query params: `status`, `skip`, `limit` | No |
| GET | `/tasks/{task_id}` | Get one task (404 if missing) | No |
| PUT | `/tasks/{task_id}` | Update a task (404 if missing) | No |
| DELETE | `/tasks/{task_id}` | Delete a task (204, or 404 if missing) | No |
| POST | `/signup` | Register a new user (201) | No |
| POST | `/login` | Log in and receive a JWT access token | No |
| GET | `/users/me` | Get the logged-in user | Bearer token |

In the interactive docs, use the **Authorize** button to log in and call protected routes.

## API Documentation

![Swagger UI](screenshots/swagger-docs.png)

## Future Improvements

- Link tasks to users (owner ID) and protect the task routes with authentication
- Switch from SQLite to PostgreSQL and add database migrations with Alembic
- Add docker-compose and a volume so data persists
- Add a GitHub Actions workflow to run the tests on every push

## Author

Mohan Kumar, [GitHub](https://github.com/gundarapumohankumar01-afk)