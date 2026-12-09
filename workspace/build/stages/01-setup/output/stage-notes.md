# Build 01: Project Setup
Status: awaiting review
Date: 2026-12-08

## What changed
- Created the `djangovenv` virtual environment (Python 3.12.10) and installed Django 5.2.20, django-bootstrap5, whitenoise, gunicorn
- Created the `ai_portfolio` project at the repo root and the `portfolio` and `users` apps
- Wrote `settings.py` per code-conventions "Settings": DEBUG from `RENDER`, SECRET_KEY from the environment (fails to start without it when DEBUG is off), allowed hosts, CSRF origins, secure cookies in production, WhiteNoise, static paths, Chicago time zone, login/logout redirects
- Static storage is set through Django 5.2's `STORAGES` setting (the older `STATICFILES_STORAGE` name was removed in Django 5.1); same `CompressedStaticFilesStorage` the conventions call for
- Root URLs (`admin/`, `users/`, `''`), `portfolio` namespace with an `index` route, empty `users` namespace
- Placeholder home page: "Portfolio coming soon."
- Folder skeleton with `.gitkeep` files, `site.css` stub, `start.sh`, `.gitignore`, `requirements.txt`, README stub
- `git init` on branch `main` and the first commit

## Files touched
- `ai_portfolio/settings.py`, `ai_portfolio/urls.py` (plus generated `asgi.py`, `wsgi.py`, `__init__.py`)
- `portfolio/urls.py`, `portfolio/views.py`, `portfolio/templates/portfolio/index.html` (plus generated app files)
- `users/urls.py` (plus generated app files)
- `portfolio/fixtures/.gitkeep`, `templates/.gitkeep`, `static/img/projects/.gitkeep`, `static/img/owner/.gitkeep`
- `static/css/site.css`
- `manage.py`, `requirements.txt`, `start.sh`, `.gitignore`, `README.md`

## Audit
| Check | Result |
|---|---|
| Server runs | PASS: `/` returns 200 with "Portfolio coming soon." (checked with DEBUG on and with DEBUG off) |
| System check | PASS: no issues |
| Deploy check | PASS: with `RENDER=1` and a 50+ character random key, only W004 (HSTS) and W008 (SSL redirect). With the literal `SECRET_KEY=test` Django also adds W009 (key too short), which is a warning about the test value, not the code |
| Secret safety | PASS: no real key committed; the only key in code is a labeled dev-only fallback used when DEBUG is on. With `RENDER=1` and no key, startup fails with "SECRET_KEY environment variable is not set." |
| Static ready | PASS: `collectstatic --noinput` copied 129 files. With DEBUG off, WhiteNoise serves `site.css` and the resume PDF (200) |
| Git hygiene | PASS: `.gitignore` has all six entries; none of those paths are in the commit |
| Requirements | PASS: Django, django-bootstrap5, whitenoise, gunicorn, plus asgiref, sqlparse, tzdata (their dependencies) |
| Tests | PASS: `manage.py test` runs (0 tests) |

## Manual test steps
1. In VS Code's terminal, from the `ai-portfolio` folder: `djangovenv\Scripts\activate`
2. `python manage.py runserver`
3. Open http://127.0.0.1:8000/ and see "Portfolio coming soon."
4. Open http://127.0.0.1:8000/admin/ and see the Django admin login (no superuser yet; that comes in build 02)

## Open questions / TODOs
- Windows Application Control blocked `djangovenv\Scripts\django-admin.exe`, so I used `python -m django ...` instead. Same result. If other venv `.exe` launchers get blocked later (for example `pip.exe`), use `python -m pip`.
- No GitHub remote yet. Per the spec, I'll ask before creating or pushing to one.
- In PowerShell, `bash` points to a broken WSL install, not Git Bash. This matters for `build 08 rehearsal` (`bash start.sh`); I'll run that step from Git Bash.
