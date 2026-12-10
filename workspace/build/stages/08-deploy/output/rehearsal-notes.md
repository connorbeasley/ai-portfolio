# Build 08 Part A: Rehearsal
Date: 2026-12-10
Result: PASS. Nothing was published.

## Steps run
1. Updated `start.sh`: migrate; load `skills.json` and every `project-*.json` in one call (never `sample.json`); create the superuser from `DJANGO_SUPERUSER_*` (`|| true` on restarts); gunicorn. `set -e` stops on a real failure; `shopt -s nullglob` keeps it working with zero project files.
2. Backed up the dev database, then set production variables for the run only: `RENDER=1`, a random 60-character `SECRET_KEY`, throwaway `DJANGO_SUPERUSER_*`.
3. Render build command: `pip install -r requirements.txt && python manage.py collectstatic --noinput`.
4. Deleted `db.sqlite3` and ran `start.sh` in Git Bash with the venv's Python. The gunicorn line was swapped for `runserver` in this local run only (gunicorn doesn't run on Windows); every other line ran as written.
5. Checked pages, static files, the 404, and login.
6. Stopped, ran `start.sh` again without deleting the database.
7. `check --deploy`, secret scan.
8. Restored the dev database (your `admin` login and sample data are back).

## Audit
| Check | Result |
|---|---|
| Fresh start | PASS: 22 migrations, 33 objects loaded (Pickleball, 29 skills, 3 screenshots), superuser created; every nav page and the Pickleball page return 200 |
| No sample data | PASS: `start.sh` never loads `sample.json`; no "Sample Project" on any page |
| Re-run safe | PASS: second run had no migrations to apply, reloaded the fixtures, skipped the existing superuser; counts unchanged (1 project, 29 skills, 3 screenshots, 1 user) |
| Production mode | PASS: with `RENDER=1`, WhiteNoise served `site.css` (text/css), project images (image/png), and the resume PDF (application/pdf) |
| Production 404 | PASS: `/nope/` shows the styled "Page not found" page |
| Deploy check | PASS: only W004 (HSTS) and W008 (SSL redirect) |
| No secrets | PASS: no real password, key, or superuser credential in any tracked file (only fake passwords inside tests and a made-up example key in build 03 notes) |

## Found during the rehearsal (not bugs)
- **Login over plain HTTP returns 403 locally with `RENDER=1`.** That's the secure-cookie settings working: `CSRF_COOKIE_SECURE` and `SESSION_COOKIE_SECURE` only send cookies over HTTPS, and Render is always HTTPS. Simulating Render's HTTPS proxy (`X-Forwarded-Proto: https`), login worked: 302 to Home, Secure session cookie, Admin and Log out in the navbar. To log in locally, use normal dev mode (no `RENDER=1`).
- `createsuperuser` prints "That username is already taken." on a restart. Expected; `|| true` keeps going.

## For Part B (publish)
- Render settings from `render-setup.md`: build command as above, start command `bash start.sh`, `PYTHON_VERSION=3.12.10` (matches local).
- Environment variables to enter in Render: `SECRET_KEY` (new random key), `PYTHON_VERSION`, `DJANGO_SUPERUSER_USERNAME`, `DJANGO_SUPERUSER_EMAIL`, `DJANGO_SUPERUSER_PASSWORD`.
- Re-run this rehearsal after more projects load or after build 10.

## Final re-run before publish (Dec 10, evening)
Same steps, now with 3 projects (Job Search, Handyman, Pickleball), 32 skills, and the Chatbase bubble. Nothing was published; the dev database was restored afterward.

| Check | Result |
|---|---|
| Fresh start | PASS: 43 objects loaded; 3 projects, 32 skills, 8 screenshots, 1 superuser; every nav page, login, and all 3 project pages return 200 |
| No sample data | PASS: no "Sample Project" on any page |
| Re-run safe | PASS: second run reloaded fixtures, skipped the existing superuser; counts unchanged |
| Production mode | PASS: DEBUG off; WhiteNoise served site.css, a Handyman image, and the resume PDF with the right types |
| Production 404 | PASS: styled "Page not found" |
| Deploy check | PASS: only W004 and W008 |
| No secrets | PASS: only the labeled local-development fallback key in settings.py (used only when DEBUG is on) |
| Assistant | PASS: Chatbase script on every page, including login |
