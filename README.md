# todo-api-fastapi

A small REST API to manage a to-do list, built with FastAPI and SQLModel.

I made it to practise a layered FastAPI project: routes, CRUD functions, models and schemas
in separate folders, with tests that do not touch the real database.

## What it does

The API is under `/api/v1/tareas` ("tareas" means "tasks"). Each task has `id`, `titulo`
(title), `descripcion` (description) and `completada` (done).

| Method | Path | What it does |
|---|---|---|
| POST | `/api/v1/tareas/` | Create a task. Returns 201. |
| GET | `/api/v1/tareas/` | List tasks (first 100). |
| GET | `/api/v1/tareas/{id}` | Get one task, or 404. |
| PATCH | `/api/v1/tareas/{id}` | Change only the fields you send, or 404. |
| DELETE | `/api/v1/tareas/{id}` | Delete a task. Returns 204, or 404. |

Data is stored in a SQLite file, `todo_db.sqlite`. The tables are created when the app starts.

## Project layout

```text
app/
  main.py               FastAPI app and startup
  database.py           SQLite engine
  api/deps.py           database session for each request
  api/v1/endpoints/     HTTP routes
  crud/                 database queries
  models/               SQLModel table
  schemas/              input and output schemas
tests/
  conftest.py           in-memory SQLite for tests
  api/test_tareas.py    endpoint tests
```

## How to run it

You need Python 3.12.

```bash
python -m venv venv
venv\Scripts\activate        # on Linux or macOS: source venv/bin/activate
pip install -r requirements.txt
fastapi dev app/main.py
```

Then open http://127.0.0.1:8000/docs to try the API.

With Docker:

```bash
docker compose up --build
```

`docker-compose.yml` mounts `todo_db.sqlite` from the project folder. Create an empty file with
that name before the first run, or Docker will create a folder there instead.

## Tests

```bash
pytest -v
pytest --cov=app --cov-report=term-missing
```

There are 9 tests. They replace the database session with an in-memory SQLite database, so they
run fast and do not change `todo_db.sqlite`. Line coverage is 95%.

## What is missing

- No users or authentication.
- No database migrations. The table is created with `create_all`.
- The list endpoint has `skip` and `limit` in the CRUD layer, but the route does not expose them yet.
