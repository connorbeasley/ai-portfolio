# Build 09: QA and Interview Readiness
Status: awaiting review
Date: 2026-12-10

## What changed
- Ran every automated check in `qa-checklist.md` locally (dev mode and production mode with `RENDER=1`, after `collectstatic`) and on the live site.
- Fixed during QA (committed separately): the Chatbase bubble didn't load on the Skills page because the Chatbase skill card had `id="chatbase"`, which browsers expose as `window.chatbase` and which breaks the snippet. Skill card ids are now `skill-<slug>`; a test guards it.
- Wrote `output/demo-walkthrough.md` from each project's interview prep.
- No page text needed changing.

## Files touched
- `workspace/build/stages/09-qa/output/demo-walkthrough.md`, `stage-notes.md`
- (fix commit 4ec3145) `portfolio/templates/portfolio/index.html`, `project.html`, `skills.html`, `static/css/site.css`, `portfolio/tests.py`, three build specs

## Results
| ID / check | Local | Live | Note |
|---|---|---|---|
| R1 to R7 pages load from the navbar | PASS | PASS | All 200; every page linked in the navbar |
| R4 project detail pages | PASS | PASS | 6 published |
| R8 models, views, templates, auth | PASS | PASS | Edit page redirects anonymous visitors to login; login page loads |
| P1 Chatbase on every page | PASS | PENDING | Script on all 14 pages. Live Skills page still serves the old `id="chatbase"` until the fix deploys |
| P1 test questions | PASS (Dec 10, build 10) | PASS | Connor confirmed answers; re-ask one before the interview |
| P2 n8n | PASS | PASS | Job Search Agent and Handyman Agent |
| P3 LangChain | PASS | PASS | LangChain Chatbot (Claude), Colab demo tested by Connor |
| P4 Google AI Studio media | PASS | PASS | Homecoming: AI Movie Trailer; trailer serves as video/mp4 with range support |
| P5 scikit-learn | PASS | PASS | Colab demo tested by Connor |
| P6 Django | PASS | PASS | Pickleball page |
| Registry: every required project live | PASS | PASS | 6 of 6 |
| D1 to D10 order, no TODO | PASS | PASS | All 6 in order. Job Search and Handyman have no GitHub/demo link (D10 says "if available"); their pages say so |
| M1 Project model, M2 Skill model | PASS | PASS | Plus Screenshot |
| X1 to X5 design and navigation | PASS | PASS | Shared header bands, cards, buttons; every page within 2 clicks of Home |
| S1 public repo, README live link and run steps | PASS | PASS | |
| S2 live URL loads every page | PASS | PASS | |
| No placeholders (TODO, Sample Project, lorem) | PASS | PASS | |
| Voice (em dashes, banned words) | PASS | n/a | Fixtures and templates |
| Images exist, alt text | PASS | PASS | |
| Accent contrast with white text | PASS | n/a | Lowest 5.02:1 (n8n amber) |
| Unique page titles | PASS | n/a | 12 pages |
| Styled 404 | PASS | PASS | |
| `check --deploy` | PASS | n/a | Only W004, W008 (and W009 from the throwaway local key) |
| Tests | PASS | n/a | 55 tests |
| External links | PASS | PASS | Both repos, both code folders, Pickleball demo, GitHub profile return 200. LinkedIn blocks automated checks (999): Connor checks by hand |
| 375px layout, keyboard focus | Connor | Connor | Manual: phone width on every page; Tab through Home and one project |
| Linked repo: Pickleball | see below | | DEBUG is off in production; settings keep a hard-coded fallback SECRET_KEY |

## Linked repo fixes (Pickleball, Connor decides)
| Priority | Fix |
|---|---|
| Should | `settings.py` falls back to a committed `django-insecure-...` key if `SECRET_KEY` isn't set. Confirm Render has `SECRET_KEY` set for that service (then production never uses the fallback), and optionally raise an error instead of falling back when DEBUG is off, like this portfolio does |
| Should | README "Not built" table still lists "Calendar dates for each week", which spec 19 added. Remove that row |
| Should | Restart that Render service before the interview so demo data is fresh (the README shares the demo password) |
| Nice | `/admin` has no styling with DEBUG off; WhiteNoise would fix it |

## Manual test steps
1. After the fix deploys: open /skills/ on the live site (Ctrl+F5); the chat bubble appears.
2. At 375px wide (DevTools device toolbar), check every page: no sideways scroll, buttons tappable, bubble not covering the menu.
3. Tab through Home and one project page: the focus ring is always visible; the skip link appears first.
4. Open LinkedIn from the footer.
5. Ask the bubble: "What kind of job is Connor looking for?" and "What's a good lasagna recipe?"

## Open questions / TODOs
- Render hasn't deployed commit 4ec3145 (Skills page fix) yet; use Manual Deploy if needed, then re-check /skills/.
- Homecoming tool list to confirm.
- Re-upload `knowledge.txt` in Chatbase if not done since the movie project loaded.
