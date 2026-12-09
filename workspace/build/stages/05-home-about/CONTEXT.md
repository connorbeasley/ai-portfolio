# Build 05: Home and About

Build the Home page (first impression, routes people to projects) and the About page (who I am, in a few short paragraphs).

## Inputs

| Source | File/Location | Section/Scope | Why |
|---|---|---|---|
| Reference | `references/home-about-spec.md` | Full file | What each page shows |
| Config | `../../../_config/owner.md` | "Identity", "Links", "About Me", "Education", "Career Goal" | The only source of facts about me |
| Config | `../../../_config/voice-rules.md` | Full file | All page copy |
| Config | `../../../_config/design-system.md` | "Components" (Home hero, Project card, buttons), "Accessibility and Responsive Rules" | Visual rules |
| Assignment | `../../../shared/assignment.md` | R1, R2 | Required pages |

## Process

1. If `owner.md` still has placeholders this stage needs, stop and tell me to run `setup`.
2. Draft the About page copy from `owner.md` facts. Checkpoint: show me the copy in chat and wait for edits before putting it in the template.
3. Build the Home view and template.
4. Build the About view and template with the approved copy.
5. Add tests. Run the audit. Write `output/stage-notes.md`. Stop.

## Audit

| Check | Pass condition |
|---|---|
| Facts | Every fact about me on both pages appears in `owner.md`; nothing invented |
| Voice | Copy passes every hard constraint in `voice-rules.md` (search for em dashes and banned words) |
| Featured | Home shows projects with `featured = True`, published only, by `order`; if none are featured it shows the first 3 |
| Routes | Home's buttons reach Projects and Resume; every project card reaches its detail page |
| Length | About page body is under 250 words |
| Mobile | Hero text and buttons fit at 375px; buttons stack full width |
| Tests | Home lists only published featured projects; About returns 200 and contains my name |

## Outputs

| Artifact | Location | Format |
|---|---|---|
| Views, templates, CSS additions, tests | `portfolio/`, `static/css/site.css` | Code |
| Approved About copy | In the template | HTML |
| Stage notes | `output/stage-notes.md` | Format in `../../CONTEXT.md` |
