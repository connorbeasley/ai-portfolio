# Content Track

Turns raw material about each project into a detail page, without touching code. Runs once per project, any time, in any order. This is the repeatable part of the workspace: the stages stay the same, only the project changes.

## Stages

| Stage | Go to | Takes | Produces |
|---|---|---|---|
| 01 Intake | `stages/01-intake/CONTEXT.md` | `raw/<slug>/` files + my answers | `stages/01-intake/output/<slug>.md` (facts) |
| 02 Draft | `stages/02-draft/CONTEXT.md` | Intake file | `stages/02-draft/output/<slug>.md` (page text + interview prep) |
| 03 Load | `stages/03-load/CONTEXT.md` | Approved draft + images | `portfolio/fixtures/project-<slug>.json`, images in `static/`, load log |

`content <slug>` runs the first stage whose output file doesn't exist yet for that slug. To redo a stage, I say `content <slug> intake|draft|load`.

## Registries (canonical, shared by all three stages)

| File | Holds |
|---|---|
| `project-registry.md` | One row per project: slug, fixed id, order, category, accent, header style, related project, required or extra |
| `skills-registry.md` | One row per skill or tool: fixed id, slug, name, category, status |

## Raw folders

`raw/<slug>/` is where I drop anything about a project: screenshots, the original assignment sheet, exported workflow JSON, notebooks, notes, links in a `links.txt`. File names don't matter; intake sorts them out. `raw/_site/` holds my resume PDF and headshot for `setup`.

## Adding a new project (`add project <name>`)

1. Pick a lowercase-hyphen slug.
2. Add a row to `project-registry.md` with the next free id and order. Mark it `extra`.
3. Create `raw/<slug>/` and tell me to drop files there.
4. Start intake.

## Rules for every content stage

- Facts come only from raw files, the intake file, or my answers. Never invent results, numbers, or features.
- My words in the intake's "In my words" section are the source for challenge and lessons. The draft can tighten them, not replace them.
- Each stage ends with a checkpoint: show me the output and wait. My edits to an output file are final.
