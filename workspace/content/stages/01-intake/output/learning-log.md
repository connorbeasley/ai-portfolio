# Intake: learning-log
Status: partial (seeded Dec 8 from a read of the repo; run `content learning-log` to finish)
Registry id: 6
Last updated: 2026-12-08

## Source inventory
| File | What it is | Use for |
|---|---|---|
| github.com/connorbeasley/LearningLogProject | Repo, last commit Nov 18, 2026 | Facts, GitHub link |
| connor-beasley-learninglogproject.onrender.com | Live site | Demo link, screenshots |

## Original assignment
Django Project I (the professor calls it the "Campus SkillSwap Django Project"). Built by following the course's Django lessons, Parts I to VIII: project setup and models, admin site, pages with template inheritance, topic and entry pages, ModelForms for new topics and entries, editing entries, user accounts, locking data to the logged-in user, Bootstrap styling, and deployment to Render. (me, course materials)

## Facts
- What it is: A Django journal app where each user keeps a list of topics they're learning and adds dated entries summarizing what they learned. (repo)
- Who it's for (real or intended user): Students or anyone tracking what they learn. (repo home page text)
- Real client or class scenario: Class tutorial project. (me)
- How it works: Register or log in; create a topic; add entries to it; edit entries. Each user sees only their own topics. (repo)
- Features:
  - Register, log in, log out with Django's built-in auth (repo)
  - Create topics and add and edit entries with ModelForms (repo)
  - Each user only sees their own data: `@login_required` plus owner checks that return 404 (repo)
  - Bootstrap 4 styling with a responsive navbar (repo)
  - Deployed on Render with gunicorn (repo)
- Tools (skill slugs): python, django, bootstrap, html-css, sqlite, git-github, render (repo)
- Numbers or evidence: 2 apps (`MainApp`, `users`), 2 models (`Topic`, `Entry`), 6 pages plus auth pages. (repo)
- Repo link: https://github.com/connorbeasley/LearningLogProject
- Demo link: https://connor-beasley-learninglogproject.onrender.com
- Solo or team; my part: TODO (likely solo)
- Date completed (month and year): November 2026 (repo)
- Is it still live and working today: TODO

## In my words
(My answers exactly as I gave them. Do not edit.)
- Why this matters to a business: TODO (for the interview: it's the foundation I reused to build Pickleball)
- The hardest part: TODO
- How I solved it (or what I'd still fix): TODO
- What I learned: TODO
- What I'd do differently next time: TODO

## Screenshots
| Raw file | New name | Shows | Alt text draft |
|---|---|---|---|
| TODO | 01-cover.png | Home page | |
| TODO | 02-topics.png | Topics list for a logged-in user | |
| TODO | 03-topic-entries.png | One topic with entries | |
| TODO | 04-new-entry.png | New entry form | |

## Gaps
- [ ] Repo fixes before linking it (hardcoded SECRET_KEY, DEBUG on, committed db.sqlite3). See build `09-qa/references/linked-repo-fixes.md`
- [ ] Solo or team
- [ ] All "In my words" answers
- [ ] Screenshots (log in to a demo account on the live site)
- [ ] Course label on the page: "Django Project, Part 1 (Campus SkillSwap assignment)"
