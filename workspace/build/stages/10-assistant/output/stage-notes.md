# Build 10: Site assistant
Status: awaiting review
Date: 2026-12-10

## What changed
- Wrote `workspace/assistant/knowledge.md` from owner.md, the resume, and the three loaded project fixtures, plus `knowledge.txt`, an identical copy for Chatbase (it rejects .md uploads).
- Wrote `workspace/assistant/bot-setup.md`: bot name, instructions, welcome message, starters, appearance, settings checklist, test questions.
- Connor built "Connor's Portfolio Assistant" in Chatbase, uploaded knowledge.txt, published the bot, and pasted the chat bubble snippet.
- Pasted the snippet exactly as given as the last thing before `</body>` in `base.html`, under a one-line comment.
- Added a test that every main page includes the Chatbase script.
- Before the embed, in separate commits: added the AWS Student Builder Campus Leader role and an Activities section (lacrosse, then Hawk Investment Club, over $30,000) to the Resume page and owner.md; lacrosse moved out of the Education line.

## Files touched
- `portfolio/templates/portfolio/base.html`
- `portfolio/tests.py`
- `workspace/assistant/knowledge.md`, `knowledge.txt`, `bot-setup.md`
- (separate commits) `portfolio/templates/portfolio/resume.html`, `workspace/_config/owner.md`

## Audit
| Check | Result |
|---|---|
| Facts | PASS: every fact comes from owner.md, the resume PDF, or a loaded fixture. Where they differ, owner.md wins (Senior Data Analyst Assistant; alumni chair; AWS and Hawk entries added Dec 10) |
| Nothing private | PASS: no phone number, interview prep, intake notes, gaps, or weak spots |
| Scope | PASS: instructions limit the bot to professional topics and the site, forbid guessing, and point to Connor's email |
| Voice | PASS: no em dashes, no exclamation points, no banned words ("leverage" appears once as the finance term in the resume's Frost Bank bullet) |
| Every page | PASS: script present on Home, Projects, a project page, Skills, Resume, About, Contact, and the 404 page; `500.html` left out on purpose. Connor confirmed the bubble in the browser |
| Phone | PASS: Connor checked at 375px |
| Answers | PASS: Connor asked the six test questions; all answers looked right |
| Embed only | PASS: the snippet and its comment are the only change to `base.html` |
| Tests | PASS: 54 tests |

## Manual test steps
1. Run the dev server and open any page: the bubble sits bottom right.
2. Open it and ask "What kind of job is Connor looking for?" and "What's a good lasagna recipe?"
3. At 375px wide (DevTools device toolbar), the bubble doesn't block the menu button or page buttons.

## Open questions / TODOs
- After each new project loads, rewrite the Projects section of knowledge.md, copy it to knowledge.txt, and re-upload in Chatbase.
- After `build 08 publish`: add the live URL in front of every path, re-upload, and add the onrender.com domain in Chatbase if an allowlist is set.
- The resume PDF stays as is (Connor, Dec 10): the AWS role, Hawk Investment Club, and the "Senior Data Analyst Assistant" title appear on the site and in the assistant only.
