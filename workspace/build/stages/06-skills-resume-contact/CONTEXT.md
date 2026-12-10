# Build 06: Skills, Resume, Contact

Build the three remaining required pages. Skills is data-driven; Resume and Contact read from `owner.md`.

## Inputs

| Source | File/Location | Section/Scope | Why |
|---|---|---|---|
| Reference | `references/pages-spec.md` | Full file | What each page shows |
| Config | `../../../_config/owner.md` | "Identity", "Links", "Education", "Resume" | Resume and contact facts |
| Config | `../../../_config/voice-rules.md` | "Register by page", "Hard constraints" | Labels and short copy |
| Config | `../../../_config/design-system.md` | "Components", "Accessibility and Responsive Rules" | Visual rules |
| Assignment | `../../../shared/assignment.md` | R5, R6, R7, M2 | Required pages and optional Skills model |
| Data | `portfolio/fixtures/` | `sample.json`, `skills.json` if it exists | Data to test with |

## Process

1. If `owner.md` placeholders this stage needs are unfilled, or the resume PDF isn't in `static/files/`, stop and tell me.
2. Build Skills, then Resume, then Contact, each replacing its stage 03 placeholder.
3. Add tests. Run the audit. Write `output/stage-notes.md`. Stop.

## Audit

| Check | Pass condition |
|---|---|
| Skill groups | Skills appear under category headings in the fixed category order; empty categories are hidden |
| Used in | Each skill lists only published projects that use it, linked to their detail pages |
| Anchors | `/skills/#django` scrolls to and highlights the Django entry (CSS `:target`, no JavaScript) |
| Chips round trip | Clicking a tool chip on any project page lands on the right skill |
| Resume file | The PDF downloads from `/static/files/<name>.pdf` locally and with DEBUG off after `collectstatic` |
| Resume fallback | On a phone-width screen the page shows a download button even if the embedded PDF can't display |
| Contact | "Copy email" copies the address and shows "Copied" (changed Dec 10 from a mailto link); every external link opens in a new tab |
| Facts | Every resume and contact fact appears in `owner.md` |
| Tests | Skills groups by category and hides unpublished projects; Resume and Contact return 200 |

## Outputs

| Artifact | Location | Format |
|---|---|---|
| Views, templates, CSS additions, tests | `portfolio/`, `static/css/site.css` | Code |
| Stage notes | `output/stage-notes.md` | Format in `../../CONTEXT.md` |
