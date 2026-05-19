# Health App — Oblig 3

Author : Mustafa Ali

A FastAPI web service for tracking health records (BMI, category, ideal weight), containerized with Docker.

## Setup (local, without Docker)

```bash
poetry install
poetry run pytest tests/ -v
poetry run uvicorn src.health_app.api:app --reload
```

## Run with Docker

```bash
docker compose up
```

The container builds automatically on first run and starts the API on `http://localhost:8000`. Data is persisted to `./data/health_records.json` on the host machine via a volume mount.

To stop:

```bash
docker compose down
```

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/` | Health check — returns service status. |
| GET | `/records` | Returns all stored health records as a list. |
| POST | `/records` | Creates a new health record from name, weight_kg, and height_m. |

## Example curl commands

Health check:
```bash
curl http://localhost:8000/
```

List all records:
```bash
curl http://localhost:8000/records
```

Add a record:
```bash
curl -X POST http://localhost:8000/records \
  -H "Content-Type: application/json" \
  -d '{"name":"Alice","weight_kg":65,"height_m":1.70}'
```

## Interactive Docs

With the server running, open `http://localhost:8000/docs` in a browser for the Swagger UI.
