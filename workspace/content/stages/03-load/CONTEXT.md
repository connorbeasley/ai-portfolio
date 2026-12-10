# Content 03: Load

Turn one approved draft into a fixture file and put its images where the site can serve them. After this stage, the project shows up on the site with no code changes.

## Inputs

| Source | File/Location | Section/Scope | Why |
|---|---|---|---|
| Previous stage | `../02-draft/output/<slug>.md` | Every section except "Interview prep" (must say `Status: approved`) | The page content |
| Registry | `../../project-registry.md` | This project's row, plus the related project's row | id, order, category, accent, featured, related id and label |
| Registry | `../../skills-registry.md` | Full table | Skill ids for `tools`; rows for `skills.json` |
| Raw images | `../../raw/<slug>/` | Only files named in the draft's screenshot table | Images to copy |
| Reference | `references/fixture-format.md` | Full file | Exact JSON shape and rules |

## Process

1. If the draft isn't `Status: approved`, stop.
2. Copy images from `raw/<slug>/` to `static/img/projects/<slug>/` using the new names in the draft. Flag any image over 1 MB or wider than 2000px for me to shrink.
3. Write `portfolio/fixtures/project-<slug>.json` per `fixture-format.md`.
4. Rewrite `portfolio/fixtures/skills.json` from every `confirmed` row in the skills registry.
5. Validate: delete the local `db.sqlite3`, `migrate`, then load `skills.json` and every `project-*.json` in one `loaddata` call. Run `python manage.py test`.
6. Open the project's detail page locally (or ask me to) and compare it against the draft.
7. If `workspace/assistant/knowledge.md` exists (build 10 done), rewrite its "Projects" section from every published project fixture, per `build/stages/10-assistant/references/assistant-spec.md`. Tell me to re-upload it in Chatbase.
8. Write the load log. Commit: `content <slug>: load`. Stop.

## Audit

| Check | Pass condition |
|---|---|
| Valid JSON | Fixture loads with no errors alongside all other fixtures |
| Ids | Project pk = registry id; screenshot pks = id * 100 + n; no pk collisions |
| Tools | Every slug in the draft's `tools` maps to a `confirmed` skill id |
| Images | Every `image` path exists under `static/` |
| Text match | Fixture text matches the draft exactly (no rewording at this stage) |
| Related | `related_project` is set only if that project's fixture exists, otherwise `null`. When the second of two related projects loads, regenerate the first one's fixture too so they point at each other |
| Line breaks | Paragraphs in long fields are separated by `\n\n`; key features by `\n` |
| Tests | `python manage.py test` passes |

## Outputs

| Artifact | Location | Format |
|---|---|---|
| Project fixture | `portfolio/fixtures/project-<slug>.json` | Django fixture JSON |
| Skills fixture | `portfolio/fixtures/skills.json` | Django fixture JSON |
| Images | `static/img/projects/<slug>/` | PNG or JPG |
| Load log | `output/<slug>.md` | Files written, images copied, audit results, anything to reload later |
| Assistant knowledge refresh | `workspace/assistant/knowledge.md` | "Projects" section rewritten (only once build 10 exists) |
