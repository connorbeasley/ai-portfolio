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
  {"model": "portfolio.project", "pk": 6, "fields": {
    "title": "Learning Log",
    "slug": "learning-log",
    "order": 6,
    "category": "web",
    "course_label": "Django Project, Part 1 (Campus SkillSwap assignment)",
    "summary": "...",
    "business_problem": "First paragraph.\n\nSecond paragraph.",
    "tools": [20, 10, 11, 21, 32, 30, 31],
    "key_features": "Feature one\nFeature two\nFeature three",
    "role": "...",
    "challenge": "...",
    "lessons_learned": "...",
    "image": "img/projects/learning-log/01-cover.png",
    "image_alt": "...",
    "github_url": "https://github.com/connorbeasley/LearningLogProject",
    "demo_url": "https://connor-beasley-learninglogproject.onrender.com",
    "demo_label": "Open live site",
    "demo_note": "",
    "related_project": 7,
    "related_label": "Part 2: Waco Regional Pickleball League App",
    "accent_color": "#0E7490",
    "header_style": "standard",
    "featured": false,
    "is_published": true,
    "date_completed": "2026-11-01"}},
  {"model": "portfolio.screenshot", "pk": 601, "fields": {
    "project": 6, "image": "img/projects/learning-log/02-topics.png",
    "alt_text": "...", "caption": "...", "order": 1}}
]
```

## Rules

- `pk`: project = registry id. Screenshots = id * 100 + 1, 2, 3 in display order. Skills = skills registry id.
- `tools`: list of skill pks in the draft's order. (The page sorts chips by skill order; the list order doesn't matter to Django.)
- Blank optional text fields are `""`, never `null`. Blank `date_completed` and `related_project` are `null`.
- `is_published`: `true` unless I say a project should stay a draft.
- `accent_color`, `header_style`, `featured`, `order`, `category`: from the registry, never from the draft.
- Escape quotes inside strings (`\"`). Use straight quotes in the JSON syntax; curly quotes inside text are fine.
- Fixtures load all together in one `loaddata` call, so a project can point at a related project in a different file.
- `sample.json` is never touched by this stage.
