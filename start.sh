#!/bin/bash
# Render runs this file to start the site.

# Stop at the first failed step so the error shows in Render's log.
set -e
# If there are no project-*.json files yet, the pattern below disappears instead of causing an error.
shopt -s nullglob

# 1. Build the database tables.
python manage.py migrate

# 2. Load skills and every project in ONE call, so projects can point at skills. Never sample.json.
python manage.py loaddata portfolio/fixtures/skills.json portfolio/fixtures/project-*.json

# 3. Create my admin login from Render's DJANGO_SUPERUSER_* variables.
#    "|| true": on a restart the user already exists, and that's fine, so keep going.
python manage.py createsuperuser --noinput || true

# 4. Start the web server. Gunicorn uses Render's PORT variable automatically.
gunicorn ai_portfolio.wsgi:application
