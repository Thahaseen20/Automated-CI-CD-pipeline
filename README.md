# Automated CI/CD Pipeline (Django + GitHub Actions + Docker)

A small Django service wired to a full CI/CD pipeline.

## Pipeline
**CI (`ci.yml`)** — on every push/PR
1. Code quality: ruff (lint), black (format), bandit (security), pip-audit (dependencies)
2. Tests: unit + integration tests against real PostgreSQL, Python 3.11/3.12 matrix, coverage gate (85%)
3. Docker build check + container smoke test on `/health/`

**CD (`cd.yml`)** — after CI passes on `main`
1. Build and push image to GitHub Container Registry (`latest` + commit SHA tags)
2. Optional SSH deploy to a server, followed by a health check

## Run locally
```bash
pip install -r requirements-dev.txt
python manage.py migrate && python manage.py runserver
python manage.py test
ruff check . && black --check .
docker compose up --build
```

## Deploy setup (optional)
Repo variable `DEPLOY_ENABLED=true`; secrets `DEPLOY_HOST`, `DEPLOY_USER`, `DEPLOY_SSH_KEY`;
create an `production` environment; put app env vars in `/opt/app/.env` on the server.

## API
`GET /health/` · `GET /tasks/` · `POST /tasks/ {"title": "..."}`
