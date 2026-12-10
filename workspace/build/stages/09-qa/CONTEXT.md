# Build 09: QA and Interview Readiness

Check the finished site against every assignment requirement, fix what fails, clean up the repos the site links to, and prepare the interview walkthrough.

## Inputs

| Source | File/Location | Section/Scope | Why |
|---|---|---|---|
| Reference | `references/qa-checklist.md` | Full file | Every check to run |
| Reference | `references/linked-repo-fixes.md` | Full file | Fixes for the Pickleball repo |
| Reference | `references/demo-walkthrough.md` | Full file | Interview walkthrough template |
| Assignment | `../../../shared/assignment.md` | Full file | The requirement IDs being checked |
| Config | `../../../_config/voice-rules.md` | "Hard constraints" | Text scan |
| Content | `../../../content/project-registry.md` | Full file | Which projects must be live |
| Content | `../../../content/stages/02-draft/output/` | "Interview prep" section of each file | Walkthrough talking points |
| Assistant | `../10-assistant/references/assistant-spec.md` | "Test questions" | P1 checks |

## Process

1. Run every check in `qa-checklist.md` locally (production mode, per the build 08 rehearsal). Record PASS/FAIL. After `build 08 publish`, run the checks again on the live URL.
2. Fix FAIL items that are inside this repo. List anything that needs me (missing screenshots, missing content).
3. Checkpoint: show me the results table before fixing anything that changes page text.
4. Walk me through `linked-repo-fixes.md`. Those repos are separate, so I decide when to make each fix.
5. Fill `demo-walkthrough.md` into `output/demo-walkthrough.md` using real project names and the interview prep sections.
6. Write `output/stage-notes.md` with the full results table. Stop.

## Audit

| Check | Pass condition |
|---|---|
| Requirements | Every ID in `assignment.md` (R, P, D, M, X, S) is PASS or has my written OK to skip |
| Registry | Every project in `project-registry.md` with status `required` is published live |
| Tests | `python manage.py test` passes |
| Linked repos | Every repo linked from the site has no committed secret key and DEBUG off in production |
| Walkthrough | `output/demo-walkthrough.md` exists and fits a 5 to 7 minute walkthrough |

## Outputs

| Artifact | Location | Format |
|---|---|---|
| Fixes | Repo | Code |
| Demo walkthrough | `output/demo-walkthrough.md` | Markdown |
| Stage notes with results table | `output/stage-notes.md` | Format in `../../CONTEXT.md` |
