# Fixture Format

Django fixture JSON: a list of objects, each with `model`, `pk`, and `fields`. Field names must match build 02 `models.md` exactly.

## skills.json (rewritten in full every load)

```json
[
  {"model": "portfolio.skill", "pk": 10, "fields": {
    "name": "Django", "slug": "django", "category": "framework", "order": 1, "note": ""}}
]
```

## project-<slug>.json (one project plus its screenshots)

```json
[
  {"model": "portfolio.project", "pk": 7, "fields": {
    "title": "Waco Regional Pickleball League App",
    "slug": "pickleball-league",
    "order": 7,
    "category": "web",
    "course_label": "...",
    "summary": "...",
    "business_problem": "First paragraph.\n\nSecond paragraph.",
    "tools": [20, 10, 11, 21, 32, 30, 31],
    "key_features": "Feature one\nFeature two\nFeature three",
    "role": "...",
    "challenge": "...",
    "lessons_learned": "...",
    "image": "img/projects/pickleball-league/01-cover.png",
    "image_alt": "...",
    "github_url": "https://github.com/connorbeasley/Django_Project_2-Pickleball",
    "demo_url": "https://django-project-2-pickleball.onrender.com/",
    "demo_label": "Open live site",
    "demo_note": "",
    "related_project": null,
    "related_label": "",
    "accent_color": "#0E7490",
    "featured": true,
    "is_published": true,
    "date_completed": "2026-12-01"}},
  {"model": "portfolio.screenshot", "pk": 701, "fields": {
    "project": 7, "image": "img/projects/pickleball-league/02-standings.png",
    "alt_text": "...", "caption": "...", "order": 1}}
]
```

## Rules

- `pk`: project = registry id. Screenshots = id * 100 + 1, 2, 3 in display order. Skills = skills registry id.
- `tools`: list of skill pks in the draft's order. (The page sorts chips by skill order; the list order doesn't matter to Django.)
- Blank optional text fields are `""`, never `null`. A blank `date_completed` or `related_project` is `null`.
- `is_published`: `true` unless I say a project should stay a draft.
- `accent_color`, `featured`, `order`, `category`, `related_project`, `related_label`: from the registry, never from the draft.
- Skill `note`: from the skills registry's `note` column (blank cell = `""`).
- Escape quotes inside strings (`\"`). Use straight quotes in the JSON syntax; curly quotes inside text are fine.
- Fixtures load all together in one `loaddata` call, so a project can point at skills defined in `skills.json`.
- `sample.json` is never touched by this stage.
