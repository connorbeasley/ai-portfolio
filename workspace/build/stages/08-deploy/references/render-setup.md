# Render Setup

## How the data works

The SQLite database is never committed. Every time Render starts the app, `start.sh` builds a fresh database and loads the fixtures from the repo. To change content for good: update the content track, commit, push. Render redeploys on its own.

## start.sh (what it must do, in order)

1. `python manage.py migrate`
2. Load `portfolio/fixtures/skills.json` and every `portfolio/fixtures/project-*.json` in **one** `loaddata` call (one call lets projects point at skills and at each other). Never load `sample.json`. If no project fixtures exist yet, load just skills and keep going.
3. Create the superuser from environment variables with `python manage.py createsuperuser --noinput`. Django reads `DJANGO_SUPERUSER_USERNAME`, `DJANGO_SUPERUSER_EMAIL`, `DJANGO_SUPERUSER_PASSWORD` on its own. If the user already exists, keep going instead of crashing (`|| true`, with a comment saying why).
4. `gunicorn ai_portfolio.wsgi:application`

Add a one-line comment above each step. Keep it short enough to explain in 20 seconds.

## Local rehearsal (Part A)

Mimics Render on my machine. Run in a terminal with the venv active, from the repo root:

1. Set production mode for this terminal only: `RENDER=1`, `SECRET_KEY=<any long random string>`, and the three `DJANGO_SUPERUSER_*` variables with throwaway local values. (PowerShell: `$env:RENDER="1"` and so on. Mac/Linux: `export RENDER=1`.)
2. Run the Render build command: `pip install -r requirements.txt && python manage.py collectstatic --noinput`.
3. Delete `db.sqlite3`.
4. Run `bash start.sh`. On Windows, if `bash` isn't available (Git Bash usually provides it), run each step of `start.sh` by hand, then `python manage.py runserver` in place of gunicorn (gunicorn doesn't run on Windows; WhiteNoise still serves static files with DEBUG off).
5. Open the site. Check every nav page, two project pages, the resume PDF, a bad URL, and login.
6. Stop the server, run `bash start.sh` again without deleting the database (re-run check).
7. Close the terminal so the production variables go away.

What the rehearsal can't catch: wrong Render settings, missing Render environment variables, and Python version differences. The Troubleshooting table below covers those.

## GitHub (I do this)

1. Create a **public** repo named `ai-portfolio` on github.com/connorbeasley. Public, because I submit the link. (Pushing to GitHub earlier as a backup is fine; it doesn't publish the site.)
2. `git remote add origin ...`, `git push -u origin main`.

## Render web service (I do this)

| Setting | Value |
|---|---|
| Type | Web Service, from the GitHub repo |
| Name | `connor-beasley-ai-portfolio` (becomes the URL) |
| Runtime | Python |
| Build command | `pip install -r requirements.txt && python manage.py collectstatic --noinput` |
| Start command | `bash start.sh` |
| Instance type | Free |
| Auto-deploy | On (deploys on every push) |

Environment variables (entered in Render only, never committed):

| Key | Value |
|---|---|
| `SECRET_KEY` | A new random key. Generate with `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"` |
| `PYTHON_VERSION` | `3.12.7` (or whatever `python --version` shows locally) |
| `DJANGO_SUPERUSER_USERNAME` | My admin username |
| `DJANGO_SUPERUSER_EMAIL` | My email |
| `DJANGO_SUPERUSER_PASSWORD` | A strong password used nowhere else |

Don't set `DEBUG`. Render sets `RENDER` on its own, which turns debug off.

## Chatbase after publishing (I do this)

1. If the bot limits which websites can embed it, add the live `onrender.com` address in Chatbase.
2. Re-upload `workspace/assistant/knowledge.md` after Claude adds the live URL, so the bot can give full links.
3. Optional: add the live site as a Website source in Chatbase so it can read the pages directly.

## Free tier facts that matter for the interview

- The service sleeps after about 15 minutes with no visitors. The first visit after that takes up to a minute. **Open the site 5 minutes before the interview.**
- Anything changed on the live site (edit form, admin) disappears on the next restart. That's by design: git holds the real content.
- The chat assistant uses Chatbase message credits. Check how many are left the morning of the interview.

## Troubleshooting

| Symptom | Likely cause |
|---|---|
| Page has no styling, images 404 | `collectstatic` missing from build command, or WhiteNoise middleware out of order |
| DisallowedHost error | `.onrender.com` missing from `ALLOWED_HOSTS` |
| CSRF failed on login | `CSRF_TRUSTED_ORIGINS` missing `https://*.onrender.com` |
| App fails to start: SECRET_KEY | Key not set in Render's environment |
| loaddata error on start | A fixture points at a skill or project id that doesn't exist; check the registries |
