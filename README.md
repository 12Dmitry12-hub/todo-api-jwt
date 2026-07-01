# Todo REST API with JWT Authentication

A FastAPI + SQLite Todo API with user registration, JWT-based login, and
per-user todo CRUD — each user only sees and manages their own todos.

## Features

- User registration with bcrypt password hashing
- OAuth2 password-flow login issuing a JWT access token
- Protected `/todos` endpoints (require `Authorization: Bearer <token>`)
- Full CRUD: create, list, get, update (partial), delete
- SQLAlchemy models with a `User` → `Todo` relationship
- Pydantic v2 schemas for request/response validation
- Test suite covering the auth flow and CRUD operations

## Stack

- Python, FastAPI
- SQLAlchemy + SQLite
- python-jose (JWT), passlib + bcrypt (hashing)
- pytest + httpx for testing

## Project structure

```
todo-api-jwt/
├── app/
│   ├── main.py         # FastAPI app + router registration
│   ├── database.py     # SQLAlchemy engine/session
│   ├── models.py       # User, Todo ORM models
│   ├── schemas.py      # Pydantic request/response models
│   ├── security.py     # password hashing, JWT create/verify
│   ├── deps.py          # get_current_user dependency
│   └── routers/
│       ├── auth.py     # /auth/register, /auth/login
│       └── todos.py    # /todos CRUD
├── tests/
│   └── test_api.py
├── requirements.txt
├── requirements-dev.txt
└── .env.example
```

## Quick start

```bash
git clone https://github.com/<you>/todo-api-jwt.git
cd todo-api-jwt
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # set a real SECRET_KEY before deploying

uvicorn app.main:app --reload
```

API docs available at `http://localhost:8000/docs`.

## Usage

**Register**

```bash
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username": "alice", "password": "secret123"}'
```

**Login** (OAuth2 password flow — form data, not JSON)

```bash
curl -X POST http://localhost:8000/auth/login \
  -d "username=alice&password=secret123"
```

Response:

```json
{"access_token": "eyJhbGciOi...", "token_type": "bearer"}
```

**Create a todo**

```bash
curl -X POST http://localhost:8000/todos/ \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy milk"}'
```

**List your todos**

```bash
curl http://localhost:8000/todos/ \
  -H "Authorization: Bearer <access_token>"
```

## Running tests

```bash
pip install -r requirements-dev.txt
pytest -v
```

## Notes

`SECRET_KEY` and `ACCESS_TOKEN_EXPIRE_MINUTES` are read from the environment
(see `.env.example`). Never commit a real `SECRET_KEY` — generate one with
`openssl rand -hex 32` for production use.
