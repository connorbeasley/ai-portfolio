# Linked Repo Fixes

The portfolio links to these repos. Interviewers click GitHub links, so they need to be clean. These are separate repos: I make these changes myself (or open each repo in its own Claude Code session).

## Learning Log (github.com/connorbeasley/LearningLogProject), required page P6

| Priority | Fix |
|---|---|
| Must | `SECRET_KEY` is hardcoded in `learning_log/settings.py`. Read it from an environment variable, set a **new** key in Render (the old one stays in git history) |
| Must | `DEBUG = True` in production. Use `DEBUG = 'RENDER' not in os.environ` like Pickleball |
| Must | `db.sqlite3` is committed (user table with password hashes). Add to `.gitignore`, `git rm --cached db.sqlite3`. Note: the live site then starts with an empty database after each restart; decide if that's OK or commit a demo fixture instead |
| Should | `__pycache__/` folders committed. Add to `.gitignore`, remove from tracking |
| Should | No README. Add: what it is, "Part 1 of 2, Part 2 is Pickleball", live link, run steps |
| Should | Delete `testcode.py` (scratch script) |
| Nice | Logout is a GET link (Django 4.2 allows it but it's deprecated) |

## Pickleball (github.com/connorbeasley/Django_Project_2-Pickleball), extra project

| Priority | Fix |
|---|---|
| Should | README "Not built" table lists "Calendar dates for each week", but spec 19 added them. Remove that row |
| Should | Before the interview, restart the Render service so demo data is fresh (the README shares the demo password, so anyone could have changed things) |
| Nice | `/admin` has no styling with DEBUG off. WhiteNoise would fix it |
