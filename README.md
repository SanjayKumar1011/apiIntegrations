# API Integrations (Django)

A small Django + DRF backend that exposes two external HTTP integrations
behind clean Django views, with logging and error handling:

1. A **JSONPlaceholder** CRUD proxy (`basicAPi`) used as a sandbox to
   practice the `requests` library and `@api_view` patterns.
2. A **GitHub REST v3** client (`githubApi`) built around a small service
   class. Supports listing the authenticated user's repositories, listing
   issues, creating issues, closing issues, and listing pull requests.

The point of the project is to demonstrate the **service-layer pattern**:
keep the HTTP/I/O logic out of views, into a focused class with logging.

## Endpoints

### `basicAPi` (JSONPlaceholder passthrough)

| Method        | URL                        | Action                       |
| ------------- | -------------------------- | ---------------------------- |
| `GET`         | `/posts/`                  | List posts                   |
| `POST`        | `/posts/`                  | Create a post                |
| `GET`         | `/posts/<post_id>/`        | Retrieve a post              |
| `PUT`         | `/posts/<post_id>/`        | Update a post                |
| `DELETE`      | `/posts/<post_id>/`        | Delete a post                |

### `githubApi` (real GitHub API, needs a PAT)

| Method | URL                                   | Action                                             |
| ------ | ------------------------------------- | -------------------------------------------------- |
| `GET`  | `/github/repos/`                      | List the authenticated user's repositories         |
| `GET`  | `/github/<owner>/<repo>/issues/`      | List issues in a repository                        |

The service class (`githubApi/services/github_service.py`) also implements
`create_issue`, `close_issue`, and `get_pull_requests`; wire them into URLs
as needed.

## Tech stack

- Python 3.10+
- Django 5.2 + Django REST Framework 3.16
- `requests`
- `python-dotenv`
- SQLite (default; nothing is actually persisted by these endpoints)

## Setup

```bash
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # paste your GITHUB_PAT and GITHUB_USERNAME
python manage.py migrate
python manage.py runserver
```

## Project structure

```text
api-integrations/
├── apiIntegration/        # Django project (settings, urls, asgi, wsgi)
├── basicAPi/              # JSONPlaceholder proxy views
├── githubApi/
│   ├── services/
│   │   └── github_service.py
│   ├── views.py           # thin DRF views over the service
│   └── settings_env.py    # loads GITHUB_PAT / GITHUB_USERNAME from .env
├── manage.py
└── requirements.txt
```

## Notes

- No model persistence is involved — both integrations are pure passthroughs
  to external APIs.
- `githubApi.services.GithubService` is the file to read first; the views
  are intentionally trivial wrappers around it.
