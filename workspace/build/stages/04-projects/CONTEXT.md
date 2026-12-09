# Build 04: Projects Pages

Build the Projects list and the project detail page. This is the core of the grade and of the interview walkthrough.

## Inputs

| Source | File/Location | Section/Scope | Why |
|---|---|---|---|
| Reference | `references/projects-spec.md` | Full file | Exactly what both pages show |
| Config | `../../../_config/design-system.md` | "Components" (Project card, Tool chip, Detail section, Callout, buttons), "Project Accents", "Accessibility and Responsive Rules" | Visual rules |
| Config | `../../../_config/voice-rules.md` | "Register by page" | Wording for labels and empty states |
| Assignment | `../../../shared/assignment.md` | R3, R4, D1 to D10 | Required sections and order |
| Data | `portfolio/fixtures/` | `sample.json`, plus any `project-*.json` that exist | Data to test with |

## Process

1. Projects list view and template (with category filter).
2. Project detail view and template, sections in the exact D1 to D10 order.
3. Previous / next project links on the detail page.
4. Checkpoint: load `sample.json` and every real `project-*.json`, then ask me to review one detail page before polishing.
5. Add the tests below, including the fixture-load test from code-conventions "Testing".
6. Run the audit. Write `output/stage-notes.md`. Stop.

## Audit

| Check | Pass condition |
|---|---|
| Section order | Detail page shows D1 to D10 in assignment order, with headings matching `projects-spec.md` |
| No empty sections | A blank optional field (github, demo, related project) hides its element; required fields are never blank |
| Published only | Unpublished projects don't appear in the list, and their detail URL returns 404 for visitors |
| Filter | `?category=ml` shows only ML projects; an unknown category shows all projects with no error |
| Chips | Each tool chip links to `/skills/#<skill-slug>` |
| Accent | Card top border and detail header use the project's `accent_color`; deed-card style renders for `header_style = deed-card` |
| Images | Every `<img>` has alt text and loads; a missing image file doesn't crash the page |
| External links | GitHub/demo open in a new tab with `rel="noopener"` and screen-reader "(opens in new tab)" |
| Mobile | Cards stack to one column at 375px; detail page has no sideways scroll |
| Tests | List, filter, detail, 404-for-unpublished, section headings present, all real fixtures load |

## Outputs

| Artifact | Location | Format |
|---|---|---|
| Views, URLs, templates, CSS additions, tests | `portfolio/`, `static/css/site.css` | Code |
| Stage notes | `output/stage-notes.md` | Format in `../../CONTEXT.md` |
