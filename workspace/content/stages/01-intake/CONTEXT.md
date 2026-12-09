# Content 01: Intake

Collect every fact about one project into a single file: what's in the raw folder, what the original assignment asked for, and my own answers about the hard parts. No polished writing here; this stage gathers, it doesn't write.

## Inputs

| Source | File/Location | Section/Scope | Why |
|---|---|---|---|
| Raw material | `../../raw/<slug>/` | Every file | Screenshots, assignment sheet, exports, notes, links |
| Existing intake | `output/<slug>.md` | Full file, if it exists | Seeded or partial intake to finish, not restart |
| Reference | `references/intake-checklist.md` | "Every project" and the section for this project's type | What to collect and ask |
| Reference | `references/intake-format.md` | Full file | Output template |
| Registry | `../../project-registry.md` | This project's row | id, category, related project |
| Registry | `../../skills-registry.md` | Full table | Match tools to skill slugs |

## Process

1. List every file in `raw/<slug>/` and say what each one is. Open images to see what they show.
2. If a GitHub repo link is in the raw folder or registry, read its README and main files for facts (read only).
3. Fill every fact the files answer. Mark the source next to each fact: (file name), (repo), or (me).
4. Checkpoint: ask me, in one message, every checklist question the files didn't answer. The "In my words" questions are always asked, even if notes exist, unless the intake already has my answers.
5. Paste my answers into "In my words" exactly as I wrote them. Don't fix grammar.
6. Match tools to `skills-registry.md` slugs. Flip `candidate` to `confirmed` for skills this project used; add new rows if needed.
7. Plan screenshots: proposed file names, what each shows, draft alt text. Flag gaps (the detail page needs at least one image).
8. Run the audit. Save. Show me the "Gaps" list. Stop.

## Audit

| Check | Pass condition |
|---|---|
| Inventory | Every raw file is listed with its use, or marked "not used" |
| Sources | Every fact has a source tag |
| My words | All five "In my words" answers are filled, from me |
| Tools | Every tool maps to a skill slug in the registry |
| Images | At least one usable screenshot or a gap logged |
| Status | `Status: complete` only when Gaps holds nothing that blocks the draft |

## Outputs

| Artifact | Location | Format |
|---|---|---|
| Intake file | `output/<slug>.md` | Template in `references/intake-format.md` |
| Registry updates | `../../skills-registry.md` | Edited rows |

The intake file is my edit surface. Stage 02 reads whatever is in it.
