# Build 08: Deploy (Part B, publish)
Status: awaiting review
Date: 2026-12-10

Live site: https://connor-beasley-ai-portfolio.onrender.com/
Repo: https://github.com/connorbeasley/ai-portfolio

## What changed
- Re-ran the Part A rehearsal with all loaded content (see `rehearsal-notes.md`): PASS.
- Connor created the Render web service (build `pip install -r requirements.txt && python manage.py collectstatic --noinput`, start `bash start.sh`, free tier, auto-deploy) and entered SECRET_KEY, PYTHON_VERSION, and the three DJANGO_SUPERUSER variables in Render only.
- README: live link, repo link, free-tier wake-up note, and a loaddata step in the local run steps (PowerShell doesn't expand `project-*.json`, so it lists files by name there).
- Footer: a "Live site" link above "View this site's code".
- `workspace/assistant/knowledge.md` and `knowledge.txt`: live URL in "About this file", and every page path written as a full live link.

## Files touched
- `README.md`
- `portfolio/templates/portfolio/base.html`
- `workspace/assistant/knowledge.md`, `workspace/assistant/knowledge.txt`
- `workspace/build/stages/08-deploy/output/rehearsal-notes.md`

## Audit
| Check | Result |
|---|---|
| Live pages | PASS: Home, Projects, Skills, Resume, About, Contact, login, and all 3 project pages return 200 |
| Live static | PASS: site.css (text/css), a Handyman image (image/png), the resume PDF (application/pdf) |
| Live 404 | PASS: `/nope/` returns 404 with the styled "Page not found" page |
| Live login | PENDING: Connor logs in at /users/login/ with the Render superuser |
| Live assistant | PASS (script): Chatbase script on every live page, including the 404. Connor confirms the bubble answers on the live site |
| README | PASS: live link, repo link, local run steps checked (the loaddata wildcard fails in PowerShell, so the note is needed) |

## Manual test steps
1. Open the live site in a private window; click every nav link and one project.
2. Log in at /users/login/ with the Render superuser; Admin and Log out appear in the navbar.
3. Open the chat bubble and ask "What kind of job is Connor looking for?"

## Open questions / TODOs
- Re-upload `knowledge.txt` in Chatbase (now has live links). If the bot has an allowed-domains list, add `connor-beasley-ai-portfolio.onrender.com`.
- Remaining projects (langchain-agent, ai-studio-media, ml-scikit-learn): content only; each push redeploys. Refresh knowledge.txt after each.
- Build 09 QA.
