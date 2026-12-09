# Build 02: Models and Admin
Status: awaiting review
Date: 2026-12-08

## What changed
- Added the `Skill`, `Project`, and `Screenshot` models with every field, type, and option from `models.md`
- `Project.features_list()` splits `key_features` into trimmed, non-blank lines
- `accent_color` is checked by a `RegexValidator` (`^#[0-9A-Fa-f]{6}$`)
- First migration (`0001_initial.py`)
- Admin: Skill (list, category filter, slug auto-filled from name), Project (list with editable order/featured/published, slug auto-filled from title, two-box tool picker, screenshots edited inline)
- `sample.json`: 3 fake skills, 2 fake projects (one `standard` header, one `deed-card` header linked to the first as its related project), 1 screenshot each
- Gray 1200x675 placeholder image for the sample projects
- 9 model tests

## Files touched
- `portfolio/models.py`
- `portfolio/migrations/0001_initial.py`
- `portfolio/admin.py`
- `portfolio/tests.py`
- `portfolio/fixtures/sample.json`
- `static/img/projects/sample/placeholder.png`

## Audit
| Check | Result |
|---|---|
| Field names | PASS: every model and field name matches `models.md` (checked field by field) |
| Migration | PASS: `0001_initial.py` committed; `makemigrations --check` reports "No changes detected" |
| Admin | PASS: Skill and Project list, add, and change pages all return 200 for a superuser. The project page shows the screenshot inline and the two-box tool picker; the list page has editable order/featured/published columns. Your hand check is still to do (below) |
| Accent validation | PASS: `red` and `#12345` raise a ValidationError; `#6D28D9` passes |
| features_list | PASS: returns one trimmed string per non-blank line |
| Sample loads | PASS: on a fresh database, `loaddata sample` installed 7 objects |
| Tests | PASS: 9 tests (`__str__` x4, `features_list`, accent x3, slug uniqueness) |

## Decisions worth knowing for the interview
- **Validation timing:** the accent color validator runs when the admin or a form validates the model (`full_clean()`), not on a plain `.save()`. Every way to edit on the site goes through a form, so a bad color can't get in.
- **Sample ids in the 900s:** stage 04 loads `sample.json` alongside the real fixtures (ids 1 to 50). Using 901+ means the fake and real data never overwrite each other.
- **Screenshot has no admin page of its own:** it's edited inline on each project, which is where you'd look for it anyway.

## Manual test steps
1. From the `ai-portfolio` folder: `djangovenv\Scripts\python.exe manage.py createsuperuser` (pick any username; the password stays on your machine)
2. `djangovenv\Scripts\python.exe manage.py runserver`
3. Open http://127.0.0.1:8000/admin/ and log in
4. Click Projects: you should see Sample Project One and Two, with checkboxes you can change right on the list
5. Open Sample Project Two: the Tools picker has two boxes, and the screenshot row is at the bottom
6. Change Accent color to `red` and save: you should see "Enter a hex color like #6D28D9." Don't save the change.

## Open questions / TODOs
- None. Your local database already has the sample data loaded, so the admin has something to show.
