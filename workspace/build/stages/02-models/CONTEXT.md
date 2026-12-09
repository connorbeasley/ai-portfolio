# Build 02: Models and Admin

Create the three models that hold all portfolio content, register them in the Django admin, and add a small sample fixture for local testing.

## Inputs

| Source | File/Location | Section/Scope | Why |
|---|---|---|---|
| Reference | `references/models.md` | Full file | Canonical model and field definitions |
| Config | `../../../_config/code-conventions.md` | "Code Rules", "Testing" | Style and test rules |
| Assignment | `../../../shared/assignment.md` | M1, M2 | What the professor checks about models |

## Process

1. Write the models in `portfolio/models.py` exactly as named in `models.md`. Field names must match because content fixtures depend on them.
2. `makemigrations`, `migrate`.
3. Register all three in `portfolio/admin.py` as described in `models.md` "Admin".
4. Write `portfolio/fixtures/sample.json` per `models.md` "Sample fixture". It's fake data for local testing only and never loads on Render.
5. Add the tests listed in the Audit.
6. Create a local superuser (`createsuperuser`) and check the admin by hand.
7. Run the audit. Write `output/stage-notes.md`. Stop.

## Audit

| Check | Pass condition |
|---|---|
| Field names | Every model and field name matches `models.md` exactly |
| Migration | Migration file exists and is committed; `makemigrations --check` reports no changes |
| Admin | All three models editable in `/admin`; screenshots edit inline on a project; tools use a two-box picker |
| Accent validation | Saving `accent_color` = `red` or `#12345` fails validation; `#6D28D9` passes |
| features_list | Returns one string per non-blank line, trimmed |
| Sample loads | `python manage.py loaddata sample` succeeds on a fresh database |
| Tests | Model tests pass: `__str__`, `features_list`, accent validation, slug uniqueness |

## Outputs

| Artifact | Location | Format |
|---|---|---|
| Models, migration, admin | `portfolio/` | Code |
| Sample fixture | `portfolio/fixtures/sample.json` | Django fixture JSON |
| Stage notes | `output/stage-notes.md` | Format in `../../CONTEXT.md` |
