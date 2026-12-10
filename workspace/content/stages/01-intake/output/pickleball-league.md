# Intake: pickleball-league
Status: partial (seeded Dec 8 from a read of the repo and README; run `content pickleball-league` to finish)
Registry id: 7
Last updated: 2026-12-08

## Source inventory
| File | What it is | Use for |
|---|---|---|
| github.com/connorbeasley/Django_Project_2-Pickleball | Repo, last commit Dec 3, 2026; README, CLAUDE.md, 25 numbered specs, test plan | Facts, process story, GitHub link |
| django-project-2-pickleball.onrender.com | Live site with demo logins in the README | Demo link, screenshots |

## Original assignment
Django Project II: take the Learning Log framework and build a new site, a league and tournament app based on requirements from the Director of Pickleball at Waco Regional. Adds user accounts, per-user data, Bootstrap styling, and deployment to Render. Due Dec 3, 2026. (me, repo)

## Facts
- What it is: A Django app that lets a pickleball director run multi-week leagues and one-day tournaments: build schedules, assign courts and times, record scores, and publish standings anyone can view. (README)
- Who it's for (real or intended user): The Director of Pickleball at Waco Regional, her co-admins, players, and spectators. (README)
- Real client or class scenario: TODO (confirm: real person who gave requirements, or a scenario from the professor?)
- How it works: The director creates a tournament and divisions; players join by code, link, or invite and form teams; one button builds a round-robin schedule; courts and times are auto-assigned without conflicts; scores are entered by admins or players; standings update with tiebreakers. (README)
- Features:
  - Tournaments with divisions by level and format (mixed, men's, women's doubles, scramble) (README)
  - One-click round-robin schedule that rotates opponents across weeks (README)
  - Court and time assignment that never puts a team or a court in two games at once, across every division sharing 4 courts (README, specs 16 to 18)
  - Scramble mode: 8 players, 7 rounds, every player partners every other player once (README)
  - Score validation: points to win, win by 2, no ties, no scores before the game date (README)
  - Standings by win % or total points with tiebreakers shown on the page; forfeits count as wins but add no points (README)
  - Dropout handling: a dropped team's unplayed games become forfeits (README)
  - Roles: staff director, co-admins, players, public spectator view (README)
  - Join by code, link, or in-app invite with an inbox (README)
- Tools (skill slugs): python, django, bootstrap, html-css, sqlite, git-github, render, vs-code, claude-code, spec-driven-development, requirements-gathering (repo)
- Numbers or evidence: 7 models; 25 numbered spec files; 117 automated tests, all passing on Dec 8, 2026; about 1,500 lines in views and helpers (repo, test run)
- Process: wrote a CLAUDE.md with code rules (function-based views, the course's URL/view/template pattern, no JavaScript, no new packages, "I have to understand and explain every line"), then had Claude Code implement one spec at a time in plan mode, one commit per spec. After a Dec 1 review, specs 14 to 25 fixed double-booking, standings order, forfeits, dates, and deploy security. (repo)
- Repo link: https://github.com/connorbeasley/Django_Project_2-Pickleball
- Demo link: https://django-project-2-pickleball.onrender.com/
- Solo or team; my part: TODO (likely solo)
- Date completed (month and year): December 2026 (repo)
- Is it still live and working today: TODO

## In my words
(My answers exactly as I gave them. Do not edit.)
- Why this matters to a business: TODO
- The hardest part: TODO (candidates: the Week 2 double-booking bug; standings tiebreakers with forfeits; keeping AI-written code simple enough to explain)
- How I solved it (or what I'd still fix): TODO
- What I learned: TODO
- What I'd do differently next time: TODO

## Screenshots
| Raw file | New name | Shows | Alt text draft |
|---|---|---|---|
| TODO | 01-cover.png | Division page: court board or schedule | |
| TODO | 02-standings.png | Standings table with tiebreaker line | |
| TODO | 03-scramble.png | Scramble rounds view | |
| TODO | 04-admin-tools.png | Director's schedule tools (logged in as `director`) | |
| TODO | 05-mobile.png | Division page at phone width | |

## Gaps
- [ ] Real client or class scenario (don't say "real client" in the interview unless it was one)
- [ ] All "In my words" answers
- [ ] Screenshots
- [ ] README fixes (see build `09-qa/references/linked-repo-fixes.md`)
- [ ] Course label: decide at intake (Dec 10: no Campus SkillSwap mention; the page stands on its own)
