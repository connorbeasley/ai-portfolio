# Code Conventions

How every line of Python and every template is written. I learned Django by building the Learning Log, then used the same patterns in my Pickleball app. Match that style. If I can't explain a line in an interview, it's wrong.

## Stack

| Piece | Choice | Why |
|---|---|---|
| Python | 3.12 | Same as my other projects |
| Django | 5.2 (LTS) | Current long-term support release |
| Bootstrap | 5.3 through `django-bootstrap5` | Same pattern as `django-bootstrap4` from class |
| Static files on Render | `whitenoise` | Serves CSS and project images with DEBUG off |
| Server | `gunicorn` | Same as my other Render apps |
| Database | SQLite, rebuilt on every deploy from fixtures | Content lives in the repo; nothing can expire |
| Icons | Bootstrap Icons, one pinned CDN stylesheet in `base.html` (added in build 05) | Pairs with Bootstrap; no JavaScript, no Python package |
| Chat assistant (P1) | Chatbase embed snippet at the end of `base.html` (build 10) | Professor's requirement: an assistant bubble on every page |

`requirements.txt` holds exactly: Django, django-bootstrap5, whitenoise, gunicorn (plus their dependencies from `pip freeze`). No other packages.

## Names

- Django project package: `ai_portfolio`. Apps: `portfolio` (everything public) and `users` (login/logout only).
- URL namespaces: `portfolio`, `users`.
- Templates: `portfolio/templates/portfolio/<page>.html`, `users/templates/registration/<page>.html`. Site-wide `404.html` and `500.html` in `templates/` at the repo root.
- Static: `static/css/site.css`, `static/img/projects/<slug>/`, `static/img/owner/`, `static/files/` (resume PDF).
- Fixtures: `portfolio/fixtures/skills.json` and `portfolio/fixtures/project-<slug>.json`.

## Settings

Mirror the Pickleball settings that passed review:
- `DEBUG = 'RENDER' not in os.environ` (Render sets `RENDER` automatically).
- `SECRET_KEY`: read from the environment. Only when DEBUG is on may it fall back to a local dev key. With DEBUG off and no key, the app must fail to start.
- `ALLOWED_HOSTS = ['localhost', '127.0.0.1', '.onrender.com']`, `CSRF_TRUSTED_ORIGINS = ['https://*.onrender.com']`.
- When DEBUG is off: `SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE`, `SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')`.
- WhiteNoise middleware directly after `SecurityMiddleware`. `STATIC_ROOT = BASE_DIR / 'staticfiles'`, `STATICFILES_DIRS = [BASE_DIR / 'static']`.
- Static storage: `whitenoise.storage.CompressedStaticFilesStorage`. **Not** the Manifest version: with Manifest storage, one missing image path turns a whole page into a server error.
- `TIME_ZONE = 'America/Chicago'`. `LOGIN_URL = 'users:login'`, `LOGIN_REDIRECT_URL` and `LOGOUT_REDIRECT_URL` = `'portfolio:index'`.
- `TEMPLATES['DIRS'] = [BASE_DIR / 'templates']`.

## Code Rules

1. Function-based views only. Every page is: a path in `urls.py`, a function in `views.py`, a template.
2. `get_object_or_404` for any lookup by id or slug.
3. Public pages have no decorator. Staff-only pages: `@login_required`, then `raise Http404` if `not request.user.is_staff`.
4. ModelForms for anything that saves a model.
5. Every template extends `portfolio/base.html`. `{% load static %}` and `{% load django_bootstrap5 %}` where needed.
6. No custom JavaScript, with one approved exception (Dec 10): a short commented script on the Contact page that copies my email address to the clipboard. The only other scripts are Bootstrap's bundled JS and the Chatbase embed snippet (build 10), pasted exactly as Chatbase provides it. No custom template tags, signals, class-based views, REST APIs, or async code.
7. Inline `style` only for one thing: `style="--project-accent: {{ project.accent_color }}"` on a project's wrapper. Everything else goes in `site.css`.
8. Logout is a small POST form with `{% csrf_token %}` (Django 5 requires POST).
9. Keep functions short. One-line comment above anything that isn't obvious.
10. After any `models.py` change: `makemigrations`, `migrate`, and commit the migration.
11. Site text follows `voice-rules.md`. No em dashes anywhere, including comments.

## Code Patterns

```python
# Pattern 1: a public list page
def projects(request):
    projects = Project.objects.filter(is_published=True).order_by('order')
    context = {'projects': projects}
    return render(request, 'portfolio/projects.html', context)

# Pattern 2: a public detail page looked up by slug
def project(request, slug):
    project = get_object_or_404(Project, slug=slug, is_published=True)
    context = {'project': project}
    return render(request, 'portfolio/project.html', context)

# Pattern 3: a staff-only edit page (Learning Log's edit_entry, plus a staff check)
@login_required
def edit_project(request, slug):
    if not request.user.is_staff:
        raise Http404
    project = get_object_or_404(Project, slug=slug)
    if request.method != 'POST':
        form = ProjectForm(instance=project)
    else:
        form = ProjectForm(instance=project, data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('portfolio:project', slug=project.slug)
    context = {'project': project, 'form': form}
    return render(request, 'portfolio/edit_project.html', context)
```

## Testing

- Django `TestCase` in `portfolio/tests.py` and `users/tests.py`. Run `python manage.py test` before every commit.
- Tests build their own small data in `setUp`. They never depend on real project content.
- One test loads every real fixture with `call_command('loaddata', ...)` and checks it loads without errors (added in build stage 04).
- Each stage's Audit table says which tests to add.
