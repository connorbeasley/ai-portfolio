# Build 03: Site Layout

Build the frame every page sits in: base template, navbar, footer, page header band, CSS tokens, and error pages.

## Inputs

| Source | File/Location | Section/Scope | Why |
|---|---|---|---|
| Reference | `references/layout-spec.md` | Full file | What the frame contains |
| Config | `../../../_config/design-system.md` | "Palette", "Typography", "Spacing and Layout", "Components" (Navbar, Footer, Page header band, buttons), "Accessibility and Responsive Rules" | Exact visual values |
| Config | `../../../_config/owner.md` | "Identity", "Links" | Site title and footer links |
| Config | `../../../_config/voice-rules.md` | "Register by page" | Error page wording |
| Assignment | `../../../shared/assignment.md` | X1 to X5, R1 to R7 | Navigation must reach every required page |

## Process

1. Write `site.css`: every token from "Palette" as a CSS variable on `:root`, then typography, then components.
2. Write `portfolio/base.html` per `layout-spec.md`.
3. Add placeholder routes and plain templates for About, Projects, Skills, Resume, Contact so every nav link works. Later stages replace them.
4. Write `templates/404.html` and `templates/500.html`.
5. Checkpoint: show me a screenshot description or ask me to open the site. I may adjust colors in `design-system.md` before you continue.
6. Run the audit. Write `output/stage-notes.md`. Stop.

## Audit

| Check | Pass condition |
|---|---|
| Tokens | Every color in `site.css` comes from a `--` variable; no raw hex values outside `:root` |
| Nav | Navbar links to Home, About, Projects, Skills, Resume, Contact; every link returns 200 |
| Active link | The current page's nav link is marked (`aria-current="page"` and the underline) |
| Mobile | At 375px wide: hamburger menu opens and closes, no sideways scroll |
| Footer | Shows email, LinkedIn, GitHub from `owner.md` (or a visible TODO if setup isn't done) |
| Errors | With DEBUG off locally (`RENDER=1`, `SECRET_KEY=x`, then `collectstatic`), `/nope/` shows the styled 404 with a link home |
| Fonts | Space Grotesk headings, Inter body, JetBrains Mono chips load |
| Tests | Each nav URL returns 200; a bad URL returns 404 |

## Outputs

| Artifact | Location | Format |
|---|---|---|
| Base template, CSS, error pages, placeholder pages | `portfolio/templates/portfolio/`, `static/css/site.css`, `templates/` | Code |
| Stage notes | `output/stage-notes.md` | Format in `../../CONTEXT.md` |
