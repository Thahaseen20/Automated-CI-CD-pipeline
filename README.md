# Automated CI/CD Pipeline

A small Django task API with automated quality checks, PostgreSQL-backed tests, Docker builds, and GitHub Actions deployment.

## Pipeline

The workflow in [`.github/workflows/pipeline.yml`](.github/workflows/pipeline.yml) runs on pushes and pull requests targeting `main`:

1. **Quality:** Ruff, Black, Bandit, and pip-audit.
2. **Tests:** Django tests against PostgreSQL 16 on Python 3.11 and 3.12, with an 85% coverage threshold.
3. **Container smoke test:** builds the Docker image, starts it, and checks `/health/`.
4. **Publish:** after all checks pass on `main`, pushes `latest` and commit-SHA tags to GitHub Container Registry (GHCR).
5. **Deploy (optional):** when the `DEPLOY_ENABLED` repository variable is `true`, deploys the commit image to a Docker host over SSH.

## Run locally

Python 3.11+ is required. The app uses SQLite by default; Docker Compose starts PostgreSQL.

```bash
pip install -r requirements-dev.txt
python manage.py migrate
python manage.py runserver
python manage.py test
ruff check .
black --check .
docker compose up --build
```

Set `SECRET_KEY` for deployments. When `POSTGRES_HOST` is set, the app uses PostgreSQL and reads `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, and `POSTGRES_PORT`.

## Optional SSH deployment

The production GitHub environment must be named `production`. Configure these repository or environment secrets:

- `DEPLOY_HOST`: Docker server hostname.
- `DEPLOY_USER`: SSH user with permission to manage Docker.
- `DEPLOY_SSH_KEY`: private SSH key for that user.
- `DEPLOY_KNOWN_HOSTS`: verified SSH host key entry for the server.

Set the repository variable `DEPLOY_ENABLED` to `true` to enable deployment. The server must have Docker installed, an app environment file at `/opt/app/.env`, and permission to pull the published GHCR image. The container listens on port 8000.

## API

- `GET /health/` — returns `{"status":"ok"}`.
- `GET /tasks/` — lists tasks.
- `POST /tasks/` — creates a task from JSON such as `{"title":"Run tests"}`.
