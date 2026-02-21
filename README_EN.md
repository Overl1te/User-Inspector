# User Inspector

GitHub user stats card generator.

Project architecture:
- Vercel backend API (`api/index.py` -> `app/main.py`)
- GitHub Pages frontend + generator (`web/`)

## Features

- Two separate cards:
  - `user stats`
  - `top languages`
- Output formats: `svg` and `json`
- Unified endpoint:
  - `GET /api?username=<user>&kind=user|top-langs&format=svg|json`
- Dedicated endpoints:
  - `GET /api/stats/user/{username}.svg`
  - `GET /api/stats/user/{username}.json`
  - `GET /api/stats/top-langs/{username}.svg`
  - `GET /api/stats/top-langs/{username}.json`
  - `GET /api/top-langs?username=<user>&format=svg|json`

## Quick Start

1. Install dependencies:
```bash
pip install -e .
```

2. Configure `config.yml` (optionally set GitHub token).

3. Run API:
```bash
uvicorn app.main:app --reload
```

4. Open:
- API: `http://127.0.0.1:8000`
- Pages frontend: deploy/open `web/index.html` on GitHub Pages (or via local static server).

## URL Examples

```text
/api?username=octocat&kind=user&format=svg
/api?username=octocat&kind=top-langs&format=svg&langs_count=6
/api?username=octocat&kind=user&format=json
```

## Docker

```bash
docker compose up --build
```

Run checks in container:

```bash
docker compose run --rm test
```

## Tests

```bash
pytest -q
ruff check app tests web
```
