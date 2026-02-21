# User Inspector

Генератор карточек статистики GitHub-пользователя.

Архитектура проекта:
- backend API на Vercel (`api/index.py` -> `app/main.py`)
- frontend + generator на GitHub Pages (`web/`)

## Что умеет

- 2 отдельные карточки:
  - `user stats`
  - `top languages`
- Форматы: `svg` и `json`
- Unified endpoint:
  - `GET /api?username=<user>&kind=user|top-langs&format=svg|json`
- Совместимые отдельные endpoint'ы:
  - `GET /api/stats/user/{username}.svg`
  - `GET /api/stats/user/{username}.json`
  - `GET /api/stats/top-langs/{username}.svg`
  - `GET /api/stats/top-langs/{username}.json`
  - `GET /api/top-langs?username=<user>&format=svg|json`

## Быстрый старт

1. Установить зависимости:
```bash
pip install -e .
```

2. Настроить `config.yml` (опционально добавить GitHub token).

3. Запустить API:
```bash
uvicorn app.main:app --reload
```

4. Открыть:
- API: `http://127.0.0.1:8000`
- Pages frontend: открыть `web/index.html` через GitHub Pages или локальный static server.

## Примеры URL

```text
/api?username=octocat&kind=user&format=svg
/api?username=octocat&kind=top-langs&format=svg&langs_count=6
/api?username=octocat&kind=user&format=json
```

## Docker

```bash
docker compose up --build
```

Прогон проверок в контейнере:

```bash
docker compose run --rm test
```

## Тесты

```bash
pytest -q
ruff check app tests web
```
