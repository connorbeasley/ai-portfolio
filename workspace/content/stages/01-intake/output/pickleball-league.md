# Intake: pickleball-league
Status: complete
Registry id: 7
Last updated: 2026-12-10

## Source inventory
| File | What it is | Use for |
|---|---|---|
| github.com/connorbeasley/Django_Project_2-Pickleball | Public repo, last commit Dec 3, 2026; README, CLAUDE.md, 25 numbered specs, test plan | Facts, process story, GitHub link |
| django-project-2-pickleball.onrender.com | Live site with demo logins in the README. Returned 200 on Dec 10, 2026 after a 37-second wake-up (Render free tier) | Demo link |
| `raw/pickleball-league/image.png` | Saturday Shootout court board (Sat, Nov 21): 15 games across Courts 1 to 3, 9:00 to 11:00 AM, scores entered by the director | Cover screenshot |
| `raw/pickleball-league/image copy.png` | The same division's standings with the "How teams are ranked" line; two teams tied at 4-1 and 52 points, separated by +/- | Screenshot |
| `raw/pickleball-league/image copy 2.png` | Friday Scramble Rounds view (Fri, Nov 27): partners rotate each round, scores entered by players | Screenshot |
| `raw/pickleball-league/image copy 3.png` | Director view of a Beginner Mixed Doubles division: Add a team, Drop, Join as partner, Build schedule, and a "Too many games" validation message | Screenshot |

## Original assignment
Django Project II. The Director of Pickleball at Waco Regional, a real person, came and spoke to our class about issues she was having with her current app. Our professor made one of our assignments creating a website for her, by translating her nontechnical requests into a fully functioning website. Built on the Learning Log patterns taught in an earlier project. Adds user accounts, per-user data, Bootstrap styling, and deployment to Render. Due Dec 3, 2026. (me, repo)

## Facts
- What it is: A Django app that lets a pickleball director run multi-week leagues and one-day tournaments: build schedules, assign courts and times, record scores, and publish standings anyone can view. (README)
- Who it's for (real or intended user): The Director of Pickleball at Waco Regional, her co-admins, players, and spectators. (README)
- Real client or class scenario: A real person with a real problem, as a class assignment. She spoke to the class about her current app; the professor assigned building a site for her. Not a paid or hired engagement. I haven't met with her about the finished site yet. (me)
- How it works: The director creates a tournament and divisions; players join by code, link, or invite and form teams; one button builds a round-robin schedule; courts and times are auto-assigned without conflicts; scores are entered by admins or players; standings update with tiebreakers. (README)
- Features:
  - Tournaments with divisions by level and format (mixed, men's, women's doubles, scramble) (README)
  - One-click round-robin schedule that rotates opponents across weeks (README)
  - Court and time assignment that never puts a team or a court in two games at once, across every division sharing 4 courts (README, specs 16 to 18)
  - Scramble mode: 8 players, 7 rounds, every player partners every other player once (README)
  - Score validation: points to win, win by 2, no ties, no scores before the game date (README)
  - Standings by win % or total points, with the tiebreaker order shown on the page; forfeits count as a win or loss but add no points (README, screenshot)
  - Dropout handling: a dropped team's unplayed games become forfeits (README)
  - Roles: staff director, co-admins, players, public spectator view (README)
  - Join by code, link, or in-app invite with an inbox (README)
- Tools (skill slugs): python, django, bootstrap, html-css, sqlite, git-github, render, vs-code, claude-code, claude, spec-driven-development, requirements-gathering (repo; claude added Dec 10: I also used Claude itself on this project, per me)
- Numbers or evidence: 7 models; 25 numbered spec files; 117 automated tests, all passing on Dec 8, 2026; about 1,500 lines in views and helpers (repo, test run)
- Process: wrote a CLAUDE.md with code rules (function-based views, the course's URL/view/template pattern, no JavaScript, no new packages, "I have to understand and explain every line"), then had Claude Code implement one spec at a time in plan mode, one commit per spec. I did a review on Dec 1 that led to specs 14 to 25, which fixed double-booking, standings order, forfeits, dates, and deploy security. (repo, me)
- Repo link: https://github.com/connorbeasley/Django_Project_2-Pickleball
- Demo link: https://django-project-2-pickleball.onrender.com/
- Solo or team; my part: Solo. I gave Claude Code instructions on how to create the specs, reviewed each plan, and tested each feature myself and with Claude. The login, accounts, and page patterns came from the Learning Log taught earlier in the course; I designed the scheduling and the other features from the director's requirements. (me)
- How well I can explain it: I can explain how I got there through conversation with AI and how it works now, but not line by line yet. (me; interview prep only, not page text)
- Date completed (month and year): December 2026 (repo)
- Is it still live and working today: Yes, Dec 10, 2026. The first visit takes about 40 seconds to wake up. (check)
- Course label (decided Dec 10, applies to every project): "Artificial Intelligence: Principles and Applications" (me)

## In my words
(My answers exactly as I gave them. Do not edit.)
- Why this matters to a business: This isn't for a regular business, it's really a custom built website for a specific customer. However, business should care about this app because it proves that I know how to translate nontechnical language into proper requirements and build it out using AI and my own knowledge and experience. this sort or experience in a class is useful in the workplace because it shows adaptability, planning, organization, etc.
- The hardest part: The hardest part was just planning it all out beforehand and organizing all of the necessary information and site functionality. Essentially, creating proper and sound "bones" for the website.
- How I solved it (or what I'd still fix): I think I did a decent job, although I haven't met with the director yet so I'm not sure what she thinks and the website hasn't been graded as of yet so I don't know what my professor thinks either. I don't know what I'd fix because I think I did a good job, but obviously that could change if there's significant feedback left by my professor.
- What I learned: I learned how to synthesize information and translate it to AI efficiently, I learned how to work with django based website more in depth, and got much more familiar with claude coding effectiveness
- What I'd do differently next time: I would have recorded my meeting with the director so that my notes were clearer and the AI had access to all of the information instead of relying on my paraphrased notes.

## Screenshots
| Raw file | New name | Shows | Alt text draft |
|---|---|---|---|
| `image.png` | 01-cover.png | Saturday Shootout court board | Court board for a Saturday tournament division: 15 games across three courts from 9:00 to 11:00 AM, each with its final score |
| `image copy.png` | 02-standings.png | Standings with tiebreaker line | Standings table for six teams, with the ranking order (win %, points scored, point differential) listed above it |
| `image copy 2.png` | 03-scramble-rounds.png | Friday Scramble rounds | Scramble schedule showing rounds every 30 minutes, with partners changing each round and scores entered by players |
| `image copy 3.png` | 04-director-tools.png | Director's division tools | Director view of a division with buttons to add or drop teams and build the schedule, plus a message blocking a schedule with too many games |

## Gaps
- [ ] Demo note wording under the "Open live site" button (non-blocking; the draft proposes one)
- [ ] README "Not built" table still lists calendar dates (you said not needed; left alone)
