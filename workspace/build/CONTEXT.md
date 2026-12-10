# Build Track

Builds the Django site once, in order. Each stage is small enough to finish and test in one sitting. Exception: stage 10 was added on Dec 9 and runs out of number order (after the projects are loaded, before `build 08 rehearsal`).

## Stages

| Stage | Builds | Needs first | Cut if out of time? |
|---|---|---|---|
| `stages/01-setup/` | Project, apps, settings, static, git | Nothing | No |
| `stages/02-models/` | Project, Skill, Screenshot models, admin | 01 | No |
| `stages/03-layout/` | base.html, navbar, footer, CSS tokens, 404/500 | 02 | No |
| `stages/04-projects/` | Projects list and project detail pages | 03 + at least one loaded project | No (core of the grade) |
| `stages/05-home-about/` | Home and About pages | 04, `setup` done | No |
| `stages/06-skills-resume-contact/` | Skills, Resume, Contact pages | 04, `setup` done | No |
| `stages/07-auth/` | Login, logout, staff draft preview, edit form | 04 | Edit form only; keep login |
| `stages/08-deploy/` | Part A: local production rehearsal. Part B: publish to Render | A: 04. B: everything else done | No |
| `stages/09-qa/` | Requirement check, mobile/accessibility pass, demo script | All | No |
| `stages/10-assistant/` | Chatbase site assistant (P1): knowledge file, bot setup guide, chat bubble on every page | 04 to 06, projects loaded | No (it is P1). Run before `build 08 rehearsal` so the rehearsal tests it |

## Every stage follows the same loop

1. Plan mode: read the stage `CONTEXT.md`, then every file in its Inputs table. Show me the plan. Wait.
2. Build what the stage's spec (in its `references/`) asks for. Nothing extra.
3. Run the stage Audit. Fix anything that fails.
4. Write `output/stage-notes.md` in the format below. Stop.

## stage-notes.md format

```
# Build NN: <name>
Status: awaiting review     (I change this to "approved")
Date: <date>

## What changed
- <one line per change>

## Files touched
- <path>

## Audit
| Check | Result |
(copy the stage's Audit table with PASS/FAIL and a note)

## Manual test steps
1. <steps I can follow in the browser>

## Open questions / TODOs
- <anything you had to leave out or ask me>
```

## Shared inputs for every build stage

| Source | File | Section | Why |
|---|---|---|---|
| Config | `../_config/code-conventions.md` | "Code Rules", "Code Patterns", "Testing" | How all code is written |
| Assignment | `../shared/assignment.md` | The IDs the stage lists | What the professor checks |
