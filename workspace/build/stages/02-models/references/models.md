# Models

Canonical definitions. Content fixtures (`content/stages/03-load`) are written against these exact names. Changing a name here means changing the fixture format too.

## How these map to the assignment's suggested fields

| Assignment suggests | Our field(s) |
|---|---|
| title | `title` |
| summary | `summary` (D2) |
| description | split into `business_problem` (D3) and `role` (D6) so each detail section has its own field |
| category | `category` |
| tools_used | `tools`, a link to `Skill` (so the Skills page can show where each skill was used) |
| challenges | `challenge` (D7) |
| lessons_learned | `lessons_learned` (D8) |
| image | `image` + `image_alt`, plus extra `Screenshot` rows (D9) |
| links | `github_url`, `demo_url` (D10) |

## Skill

| Field | Type | Notes |
|---|---|---|
| `name` | CharField(50), unique | "Django", "n8n", "Prompt engineering" |
| `slug` | SlugField, unique | Used as the anchor id on the Skills page |
| `category` | CharField(20), choices | `language` Languages, `framework` Frameworks and libraries, `ai-tool` AI tools, `platform` Platforms and dev tools, `concept` Concepts |
| `order` | PositiveIntegerField, default 0 | Sort order inside a category |
| `note` | CharField(150), blank | Optional one-line context shown on the Skills page |

`__str__` returns `name`. Default ordering: `category`, `order`, `name`.

## Project

| Field | Type | Detail section | Notes |
|---|---|---|---|
| `title` | CharField(100) | D1 | |
| `slug` | SlugField, unique | | URL: `/projects/<slug>/` |
| `order` | PositiveIntegerField | | Display order on lists |
| `category` | CharField(20), choices | | `automation` Automation, `agent` AI agent, `media` Generative media, `ml` Machine learning, `web` Web app |
| `course_label` | CharField(120), blank | | Small line under the title, ties the page to the assignment. Example: "Django Project II" |
| `summary` | CharField(200) | D2 | One sentence |
| `business_problem` | TextField | D3 | |
| `tools` | ManyToManyField(Skill), related_name `projects` | D4 | |
| `key_features` | TextField | D5 | One feature per line |
| `role` | TextField | D6 | |
| `challenge` | TextField | D7 | |
| `lessons_learned` | TextField | D8 | |
| `image` | CharField(200) | D9 | Static path, example `img/projects/pickleball-league/01-cover.png` |
| `image_alt` | CharField(200) | D9 | Required |
| `github_url` | URLField, blank | D10 | |
| `demo_url` | URLField, blank | D10 | |
| `demo_label` | CharField(50), default "Live demo" | D10 | Button text |
| `demo_note` | CharField(200), blank | D10 | Example: "Demo logins are in the README." |
| `related_project` | ForeignKey('self'), null, blank, SET_NULL, related_name `+` | | Optional link to a connected project, shown at the bottom of the page (added back Dec 10, migration 0005) |
| `related_label` | CharField(100), blank | | Heading over that link, e.g. "What came from this" or "How I got here" |
| `accent_color` | CharField(7) | | Validated with a RegexValidator: `^#[0-9A-Fa-f]{6}$` |
| `featured` | BooleanField, default False | | Shown on the home page |
| `is_published` | BooleanField, default True | | Hidden from the public when False |
| `date_completed` | DateField, null, blank | | Shown as "Completed Nov 2026" |

Methods:
- `__str__` returns `title`.
- `features_list()` returns `key_features` split into lines, trimmed, blanks removed.

Default ordering: `order`.

**Removed Dec 9:** `header_style` (it only existed for a special header style that no project uses anymore). Migration `0002_remove_header_style`. Also removed Dec 10: the `chatbot` category choice (P1 is the site assistant, not a project). Migration `0003`. Also removed Dec 10: `related_project` and `related_label` (migration `0004`), then added back the same day for the two n8n projects, with `related_label` now used as the section heading (migration `0005`).

**Why images are text paths, not ImageField:** Render's free disk resets on every restart, so uploaded files would vanish. Images live in `static/img/projects/<slug>/` in the repo, and templates use `{% static project.image %}`.

## Screenshot

| Field | Type | Notes |
|---|---|---|
| `project` | ForeignKey(Project), CASCADE, related_name `screenshots` | |
| `image` | CharField(200) | Static path |
| `alt_text` | CharField(200) | Required |
| `caption` | CharField(200), blank | Shown under the image |
| `order` | PositiveIntegerField, default 0 | |

`__str__` returns `"<project title>: <caption or image>"`. Default ordering: `order`.

## Admin

- Skill: `list_display` name, category, order; `list_filter` category; `prepopulated_fields` slug from name.
- Project: `list_display` title, category, order, featured, is_published; `list_editable` order, featured, is_published; `prepopulated_fields` slug from title; `filter_horizontal` tools; Screenshot as a `TabularInline`.

## Sample fixture

`portfolio/fixtures/sample.json`: 3 skills and 2 obviously fake projects ("Sample Project One", "Sample Project Two") with every field filled, 1 screenshot each, image paths pointing at `img/projects/sample/placeholder.png` (create a simple placeholder PNG). Lets stages 03 to 07 be tested before real content exists. Never loaded by `start.sh`.
