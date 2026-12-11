# Build 08: Deploy

Two parts. **Part A (`build 08 rehearsal`)** runs the exact production setup on my machine so problems show up early, with nothing published. **Part B (`build 08 publish`)** puts the finished site on Render, once, when every other stage is done. Never start Part B unless I type `build 08 publish`.

## Inputs

| Source | File/Location | Section/Scope | Why |
|---|---|---|---|
| Reference | `references/render-setup.md` | Part A: "How the data works", "start.sh", "Local rehearsal". Part B: full file | Start script, rehearsal steps, Render settings |
| Config | `../../../_config/code-conventions.md` | "Stack", "Settings" | What the settings already handle |
| Assignment | `../../../shared/assignment.md` | S1, S2 | Submission links |
| Data | `portfolio/fixtures/` | File names only | Which fixtures `start.sh` must load |

## Process

**Part A: rehearsal (after stage 04; re-run after any stage that changes settings, static files, or fixtures)**
1. Update `start.sh` per `render-setup.md`.
2. Run "Local rehearsal" from `render-setup.md` exactly as written.
3. Fix anything that breaks. Write `output/rehearsal-notes.md` (date, steps run, PASS/FAIL per Part A audit row). Stop.

**Part B: publish (only on `build 08 publish`, after stages 01 to 07 and the local 09 checks)**
4. Re-run Part A one last time.
5. Checkpoint: ask me to create the GitHub repo and the Render web service by hand (steps in `render-setup.md`). Don't type passwords or keys yourself; I enter them in Render.
6. After I confirm the deploy finished, check the live site (or ask me to) against the Part B audit.
7. Add the live URL and repo URL to the README and the footer. Add the live URL to `workspace/assistant/knowledge.md` and remind me to re-upload it in Chatbase (and to add the live domain if the bot restricts domains). Commit, push (Render redeploys).
8. Write `output/stage-notes.md`. Stop.

## Audit

| Part | Check | Pass condition |
|---|---|---|
| A | Fresh start | Delete `db.sqlite3`, run the start steps, every real project and skill appears |
| A | No sample data | No "Sample Project" on any page; `start.sh` loads only `skills.json` and `project-*.json` |
| A | Re-run safe | Running the start steps twice in a row doesn't error or duplicate anything |
| A | Production mode | With `RENDER=1` set, pages load under gunicorn with CSS, images, and resume PDF served by WhiteNoise |
| A | Production 404 | A bad URL shows the styled 404, not the yellow debug page |
| A | Deploy check | `check --deploy` shows no errors (HSTS and SSL redirect warnings are fine) |
| A | No secrets | No password, key, or superuser credential appears in any committed file |
| B | Live pages | Every nav page returns 200 on the live URL |
| B | Live static | CSS, project images, and the resume PDF load on the live site |
| B | Live 404 | A bad URL shows the styled 404 page |
| B | Live login | I can log in with the superuser from Render's environment variables |
| B | Live assistant | The chat bubble opens on the live site and answers a question about me |
| B | README | Live link, repo link, and local run steps are correct |

## Outputs

| Artifact | Location | Format |
|---|---|---|
| Updated `start.sh` | Repo root | Code |
| Rehearsal notes | `output/rehearsal-notes.md` | Short checklist |
| Live site, README and footer links | Render, repo root, `portfolio/templates/portfolio/base.html` | URL in stage notes |
| Stage notes (Part B) | `output/stage-notes.md` | Format in `../../CONTEXT.md` |
