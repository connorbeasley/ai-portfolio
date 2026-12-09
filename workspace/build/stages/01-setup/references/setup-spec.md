# Setup Spec

## Target layout after this stage

```
ai-portfolio/                  (repo root)
├── CLAUDE.md                  (already exists)
├── workspace/                 (already exists)
├── ai_portfolio/              (settings.py, urls.py, wsgi.py, asgi.py)
├── portfolio/                 (app: views.py, urls.py, models.py, admin.py, tests.py)
│   ├── templates/portfolio/
│   └── fixtures/              (.gitkeep; content track writes here)
├── users/                     (app: urls.py, tests.py; login/logout come in stage 07)
├── templates/                 (.gitkeep; 404.html and 500.html come in stage 03)
├── static/
│   ├── css/site.css           (empty file with a one-line comment)
│   ├── img/projects/          (.gitkeep)
│   ├── img/owner/             (.gitkeep)
│   └── files/                 (.gitkeep; resume PDF goes here)
├── manage.py
├── requirements.txt
├── start.sh
├── .gitignore
└── README.md
```

## Steps

1. `python -m venv djangovenv`, activate, `pip install Django==5.2.* django-bootstrap5 whitenoise gunicorn`.
2. `django-admin startproject ai_portfolio .` (note the dot: project at the repo root).
3. `python manage.py startapp portfolio` and `python manage.py startapp users`.
4. Add `django_bootstrap5`, `portfolio`, `users` to `INSTALLED_APPS`.
5. Apply every item in code-conventions "Settings".
6. Root `urls.py`: `admin/`, `''` includes `portfolio.urls`, `users/` includes `users.urls`. `users/urls.py` can have an empty `urlpatterns` with `app_name = 'users'` for now.
7. `portfolio/urls.py` with `app_name = 'portfolio'` and one path `''` named `index` that renders a plain template saying "Portfolio coming soon." (Stage 05 replaces it.)
8. `pip freeze > requirements.txt`.
9. `start.sh` (Render start command). For now:
   ```
   #!/bin/bash
   python manage.py migrate
   gunicorn ai_portfolio.wsgi:application
   ```
   Stage 08 adds fixture loading and superuser creation.
10. `.gitignore` per the Audit table.
11. `README.md` stub: title, one line describing the site, "Live site: (added in stage 08)", and local run steps (venv, install, migrate, runserver).
12. `git init`, first commit: `build 01: project setup`. Ask me before creating or pushing to a GitHub remote.

## Not in this stage
- Models, real templates, CSS rules, login pages, Render settings.
