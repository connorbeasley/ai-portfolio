# Build 04: Projects Pages
Status: awaiting review
Date: 2026-12-10

## What changed
- Projects list page with category filter pills (only categories that have a published project; an unknown `?category=` shows everything)
- Project card (reused by the Home page in build 05): accent top border, category label, title, course label, summary, up to 4 tool chips plus "+N more", whole card clickable, slight hover lift (off under reduced motion)
- Project detail page: header band with D1 and D2 (and course label, completed date), action buttons with the demo note, sections D3 to D10 in assignment order, screenshot grid, previous/next/all links
- `Skill.CATEGORY_ORDER` and `Project.tools_in_order()`: chips follow the Skills page order (AI tools, Frameworks, Languages, Platforms, Concepts). No migration
- Projects nav link is marked on single project pages too
- 14 new tests (26 total)

## Files touched
- `portfolio/models.py`, `portfolio/views.py`, `portfolio/urls.py`, `portfolio/tests.py`
- `portfolio/templates/portfolio/projects.html` (replaced placeholder), `project.html` (new), `project_card.html` (new), `base.html` (nav condition)
- `static/css/site.css` (section 8: projects)

## Audit
| Check | Result |
|---|---|
| Section order | PASS: test plus production-mode fetch show the eight h2 headings in D3 to D10 order; D1 and D2 are in the header band |
| No empty sections | PASS: blank GitHub/demo hide their buttons and show the "no public link" line (test); a blank course label hides its line (Sample Project Two) |
| Published only | PASS: unpublished projects are missing from the list and their URL returns 404 (tests) |
| Filter | PASS: `?category=ml` shows only ML; an unknown category shows all with 200 (tests) |
| Chips | PASS: detail chips link to `/skills/#<slug>` (test) |
| Accent | PASS: card top border and the detail band's bottom edge use the project's `accent_color` |
| Images | PASS: 4 images, all with alt text; all load with DEBUG off (200, image/png); a missing image file still renders the page (test) |
| External links | PASS: all 11 new-tab links have `rel="noopener"` and screen-reader "(opens in new tab)" text |
| Mobile | PASS: confirmed by you at 375px |
| Tests | PASS: 26 tests |

## Decisions
- **Chip order:** the Skills page order (your choice). Django's many-to-many doesn't keep the draft's order, and matching it would have needed a new model and migration.
- **Projects nav on detail pages:** marked (your choice), so visitors see they're in the Projects section.
- **Card click area:** the card has Bootstrap's `position-relative` class in its HTML, so each card's stretched link stays inside it even if `site.css` fails to load. You found this one: with a stale stylesheet, every click went to the last card.
- **Accent inline style:** `--project-accent` is set on the detail band and on the content wrapper (two separate template blocks). Both are the one inline style code rule 7 allows.

## Manual test steps
1. With DevTools open and "Disable cache" ticked, open http://127.0.0.1:8000/projects/
2. Hover a card: it lifts slightly. Click anywhere on a card: that project opens.
3. Click "Web app": only Pickleball shows. Try http://127.0.0.1:8000/projects/?category=zzz: all projects show.
4. On the Pickleball page, check the eight sections in order, click a tool chip (goes to the Skills page, which comes in build 06), and click a screenshot (opens full size).
5. At 375px wide: cards stack, no sideways scroll.

## Open questions / TODOs
- Tool chip links land on the Skills page placeholder until build 06 adds the anchors.
- Tip from this stage: keep "Disable cache" on in DevTools while styles are changing.
