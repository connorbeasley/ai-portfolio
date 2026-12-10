# Workspace Routing

Route every request to one track, then to one stage. Load nothing else until the stage's Inputs table says so.

## Task routing

| Task | Go to | Notes |
|---|---|---|
| First-time configuration | `setup/questionnaire.md` | Fills `_config/owner.md`. Run before build 05 and 06. |
| Build or fix a part of the site | `build/CONTEXT.md` | Stages 01 to 09, in order |
| Add a project or change project text | `content/CONTEXT.md` | Intake, draft, load, per project |
| Change site-wide colors, fonts, components | `_config/design-system.md` | Then re-run audits for stages 03 to 06 |
| Change writing rules | `_config/voice-rules.md` | Then re-run content 02-draft for affected projects |
| Check what the professor requires | `shared/assignment.md` | Read-only |

## What to load per task

| Task | Load | Do NOT load |
|---|---|---|
| Build stages 01, 02, 07, 08 | Stage CONTEXT.md and its Inputs, `_config/code-conventions.md` | `content/`, `_config/voice-rules.md` |
| Build stages 03 to 06 | Stage CONTEXT.md and its Inputs, `_config/design-system.md`, `_config/code-conventions.md` | `content/stages/01-intake/`, `content/stages/02-draft/` |
| Build stage 09 | Its Inputs only | Other stages' references |
| Build stage 10 (site assistant) | Stage CONTEXT.md and its Inputs, `_config/owner.md`, `_config/voice-rules.md`, `_config/code-conventions.md` | `content/raw/`, `content/stages/01-intake/`, draft "Interview prep" sections |
| Content 01-intake | `content/raw/<slug>/`, intake references | `build/`, `_config/design-system.md` |
| Content 02-draft | `01-intake/output/<slug>.md`, `_config/voice-rules.md`, draft references | `build/`, `content/raw/` |
| Content 03-load | `02-draft/output/<slug>.md`, registries, load references | `_config/voice-rules.md`, `content/raw/` (except images) |

## Shared resources

| Resource | Location | Contains |
|---|---|---|
| Config router | `_config/CONTEXT.md` | Which config file and section each task needs |
| Assignment | `shared/assignment.md` | Required pages, projects, detail fields, model, design, submission |
| Project registry | `content/project-registry.md` | Slug, id, order, category, status per project |
| Skills registry | `content/skills-registry.md` | Every skill/tool with a fixed id and category |
| Site assistant files | `assistant/` (created in build 10) | `knowledge.md` (uploaded to Chatbase) and `bot-setup.md` (instructions, welcome message, starters, settings) |

## Handoffs

- Build stages write code to the Django project and notes to their own `output/stage-notes.md`.
- Content stages hand off through `output/` folders. Stage N+1 reads stage N's output. If I edited that file, use my edited version.
- The only link between the tracks: content `03-load` writes fixture files to `portfolio/fixtures/`, and the site loads them on every deploy. Once build 10 exists, `03-load` also refreshes the "Projects" section of `assistant/knowledge.md` so the chat assistant knows about the new project.
