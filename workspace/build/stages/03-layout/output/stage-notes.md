# Build 03: Site Layout
Status: awaiting review
Date: 2026-12-09

## What changed
- `site.css`: all 12 palette colors and 3 font families as tokens on `:root`; typography at the design-system sizes; focus rings (accent on light, glow on dark); navbar, page header band, buttons (primary, glow, outline), and footer styles
- `base.html`: head (description meta, Google Fonts, Bootstrap, site.css), skip link, dark navbar with active-page underline and `aria-current`, messages area, three-column footer, Bootstrap JS
- `page_header.html`: the dark header band, included by each page with its own title and subtitle
- Home now extends base (content is still "Portfolio coming soon." until stage 05)
- Placeholder pages with routes and views: Projects, About, Skills, Resume, Contact
- Styled `404.html` (extends base) and standalone `500.html`
- 3 layout tests

## Files touched
- `static/css/site.css`
- `portfolio/templates/portfolio/base.html`, `page_header.html`, `index.html`
- `portfolio/templates/portfolio/projects.html`, `about.html`, `skills.html`, `resume.html`, `contact.html`
- `portfolio/views.py`, `portfolio/urls.py`, `portfolio/tests.py`
- `templates/404.html`, `templates/500.html` (removed `templates/.gitkeep`)

## Audit
| Check | Result |
|---|---|
| Tokens | PASS: no hex values in `site.css` outside `:root` |
| Nav | PASS: Home, Projects, Skills, Resume, About, Contact all return 200 (test, plus checked with DEBUG off) |
| Active link | PASS: test confirms exactly one `aria-current="page"`, on the current page's link; the CSS adds the 2px glow underline to the same link |
| Mobile | NOT HAND-CHECKED: the navbar collapses below 768px (Bootstrap `navbar-expand-md`), buttons go full width under 576px, and nothing has a fixed width. Please confirm at 375px (F12, then Ctrl+Shift+M) |
| Footer | PASS: email (mailto), LinkedIn, and GitHub links from `owner.md`, plus the site repo link; external links have `rel="noopener"` and "(opens in new tab)" for screen readers |
| Errors | PASS: with `RENDER=1` and `collectstatic`, `/nope/` returns 404 with the styled "Page not found" band and a link home, no debug page. `500.html` renders with no context and no database |
| Fonts | PASS: the page loads the Google Fonts stylesheet for Space Grotesk, Inter, and JetBrains Mono |
| Tests | PASS: 12 tests (9 model + 3 layout) |

## Decisions
- **Footer repo link:** the spec said TODO until stage 08, but the GitHub repo already exists, so the footer links to github.com/connorbeasley/ai-portfolio now.
- **No headline:** per the Dec 8 decision in `owner.md`, the footer shows just the name, the meta description uses the home hero sentence, and the About subtitle is the degree line.
- **Shared header band:** pages pull in `page_header.html` with Django's built-in `{% include ... with %}`, so there is no custom template tag (code rule 6).
- **Page titles:** each page adds its name in front of the site title with `{{ block.super }}`, for example "Skills | Connor Beasley - AI Portfolio".

## Manual test steps
1. `djangovenv\Scripts\python.exe manage.py runserver`, open http://127.0.0.1:8000/skills/
2. Check the dark navbar, the glow underline on "Skills", the dark header band with the short cyan bar, and the dark footer
3. Click each nav link; the underline moves to that page
4. Press Tab once on any page: "Skip to main content" appears in the top left
5. F12, then Ctrl+Shift+M, pick a 375px device: the links collapse into a menu button that opens and closes; no sideways scroll
6. (Optional) Styled 404: in a new terminal, run `$env:RENDER="1"; $env:SECRET_KEY="any-long-random-string-at-least-fifty-characters-long-1234"`, then `djangovenv\Scripts\python.exe manage.py collectstatic --noinput` and `runserver`, and open /nope/. Close that terminal afterward.

## Open questions / TODOs
- Please confirm the 375px check (Audit "Mobile" row).
