# Draft: pickleball-league
Status: approved
Registry id: 7

## title
Waco Regional Pickleball League App

## course_label
Artificial Intelligence: Principles and Applications

## summary
A Django app that lets Waco Regional's pickleball director build league schedules, assign courts, record scores, and publish standings.

## business_problem
The Director of Pickleball at Waco Regional visited our class to describe the problems she was having with her current app.

Her events mean building schedules for several divisions, fitting them onto four courts without double-booking anyone, and keeping standings right when teams forfeit or drop out. Our assignment was to turn her nontechnical requests into a working website. This app builds round-robin schedules, blocks court conflicts, and updates standings from the scores people enter.

## tools
django, python, claude-code, claude, spec-driven-development, requirements-gathering, bootstrap, sqlite, render

## key_features
One-click round-robin schedules that rotate opponents across weeks
Court and time assignment that never books a team or a court twice at once, across divisions sharing four courts
Scramble nights where every player partners every other player once
Score checks for points to win, win by two, and no ties
Standings ranked by win percentage, then points, then point differential, with the order shown on the page
Public schedules and standings for spectators, with separate tools for the director, co-admins, and players

## role
I built it solo, starting from the requests the director described in class. I gave Claude Code instructions for writing 25 numbered specs and had it build them one at a time in plan mode. I reviewed every plan before it ran and tested each feature myself and with Claude. My own review on Dec 1 led to 12 more specs that fixed double-booking, standings order, and forfeits. Login and page structure follow patterns from earlier in the course; the scheduling, courts, scramble, and standings come from her requirements.

## challenge
The hardest part was planning before building: organizing the director's requests so the app had sound bones. Her requests were nontechnical, and I was working from my own paraphrased notes of her visit. Some decisions she never stated, like treating a one-day event as a one-week tournament or counting a forfeit as a win with no points. Writing those choices into numbered specs before any code let me check the plan piece by piece. I haven't shown her the finished site yet, so her feedback will be the real test.

## lessons_learned
I learned how to organize a lot of information and hand it to an AI tool clearly enough to get working code back. I also went much deeper with Django and learned where Claude Code works well. Next time I would record the requirements meeting. Then my notes and the AI could work from the client's exact words, not my paraphrase.

## image
img/projects/pickleball-league/01-cover.png

## image_alt
Court board for a Saturday tournament division: 15 games across three courts from 9:00 to 11:00 AM, each with its final score

## screenshots
| order | image | alt_text | caption |
|---|---|---|---|
| 1 | img/projects/pickleball-league/02-standings.png | Standings table for six teams, with the ranking order (win %, points scored, point differential) listed above it | The ranking order sits above the table. Two teams tied at 4-1 with 52 points are separated by point differential. |
| 2 | img/projects/pickleball-league/03-scramble-rounds.png | Scramble schedule showing rounds every 30 minutes, with partners changing each round and scores entered by players | In a scramble, partners change every round, and players enter their own scores. |
| 3 | img/projects/pickleball-league/04-director-tools.png | Director view of a division with buttons to add or drop teams and build the schedule, plus a message blocking a schedule with too many games | The director's tools. The app refuses to build a schedule with more games than a night can hold. |

## github_url
https://github.com/connorbeasley/Django_Project_2-Pickleball

## demo_url
https://django-project-2-pickleball.onrender.com/

## demo_label
Open live site

## demo_note
Demo logins are in the GitHub README. The site can take up to a minute to wake up.

## date_completed
2026-12-01

## Interview prep
### 30-second pitch
The pickleball director at Waco Regional came to our class with problems in the app she uses to run leagues and tournaments. I turned her nontechnical requests into requirements, had Claude Code build it one spec at a time, and reviewed every plan. The app builds round-robin schedules, fits every division onto four courts without double-booking, and ranks standings with tiebreakers it explains on the page. It's live with demo logins, backed by 117 passing tests.

### Likely questions
| Question | Answer notes (bullets, my facts only) |
|---|---|
| How much of this did AI do, and can you explain it? | Claude Code wrote the code from specs I directed; I gave the instructions, reviewed every plan, and tested every feature. I can explain how each feature works and how I got there; I'm still working toward line-by-line. Have one piece ready to walk through (pick one before the interview, for example how standings break ties). |
| Was she a real client? | A real person with a real problem: she spoke to our class about her current app, and the professor made building a site for her an assignment. Not a paid engagement. |
| What was the business value? | It shows I can take nontechnical requests, turn them into clear requirements, and deliver a working product with AI tools. That's adaptability, planning, and organization, which transfers to any workplace. |
| What would you change? | Record the requirements meeting so I and the AI work from her exact words. Beyond that, I'm waiting on her feedback and my professor's grade. |
| What was hardest? | Planning the "bones" before building: organizing her requests and making the decisions she didn't state (one-day event = one-week tournament, forfeits count as wins with no points). |
| How do you know it works? | 117 automated tests, all passing on Dec 8; my own Dec 1 review found issues that became 12 more specs (double-booking, standings order, forfeits). |
| How does it avoid double-booking courts? | Every division shares four courts; the app refuses a court that doesn't exist or a game that overlaps another on the same court, using each game's length. |

### Things to show live
- Saturday Shootout court board: three divisions, four courts, nothing booked twice (open as a spectator, no login).
- A standings table: point out the ranking order line and a tie broken by +/-.
- Log in as `director` (password in the README) and show "Build schedule" and the "Too many games" message.
- Open the site a few minutes early: the first visit takes about 40 seconds.

### Weak spots to be ready for
- Line-by-line explanation: I can explain how it works, not every line yet. Be upfront, then walk through the one piece I prepared.
- Not shown to the director yet and not graded yet: say so plainly.
- Demo password is public in the README, so anyone could change demo data: restart the Render service before the interview so data is fresh.
- Built on course patterns: the login and page structure follow what we were taught; the scheduling and standings logic came from her requirements.
