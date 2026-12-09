# Build 01: Project Setup

Create an empty, working Django project with the settings, static file handling, and git setup every later stage depends on. No pages yet beyond a placeholder home.

## Inputs

| Source | File/Location | Section/Scope | Why |
|---|---|---|---|
| Reference | `references/setup-spec.md` | Full file | What to create and in what order |
| Config | `../../../_config/code-conventions.md` | "Stack", "Names", "Settings" | Exact packages, names, settings |

## Process

1. Confirm with me which folder is the repo root and that a virtual environment named `djangovenv` exists or should be created.
2. Create the project and apps exactly as named in "Names".
3. Write settings per "Settings". Read every value from the conventions file; don't improvise.
4. Create the folder layout from `setup-spec.md` with `.gitkeep` files where folders would be empty.
5. Add the placeholder home view so `runserver` shows something.
6. Write `.gitignore`, `requirements.txt`, `start.sh`, and the README stub.
7. Run the audit. Write `output/stage-notes.md`. Stop.

## Audit

| Check | Pass condition |
|---|---|
| Server runs | `python manage.py runserver` shows the placeholder home with no errors |
| System check | `python manage.py check` reports no issues |
| Deploy check | With `RENDER=1` and `SECRET_KEY=test` set in the shell, `python manage.py check --deploy` shows no errors (HSTS and SSL redirect warnings are acceptable) |
| Secret safety | No real secret in any committed file. With `RENDER=1` and no `SECRET_KEY`, startup fails with a clear error |
| Static ready | `python manage.py collectstatic --noinput` succeeds |
| Git hygiene | `.gitignore` excludes `djangovenv/`, `__pycache__/`, `db.sqlite3`, `staticfiles/`, `.env`, `.vscode/` |
| Requirements | `requirements.txt` lists only Django, django-bootstrap5, whitenoise, gunicorn and their dependencies |
| Tests | `python manage.py test` runs (zero tests is fine at this stage) |

## Outputs

| Artifact | Location | Format |
|---|---|---|
| Django project skeleton | Repo root | Code |
| Stage notes | `output/stage-notes.md` | Format in `../../CONTEXT.md` |
