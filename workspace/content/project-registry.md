# Project Registry

One row per project. The `id` is the fixture primary key and never changes once loaded. Screenshot ids are `id * 100 + n` (project 3's screenshots are 301, 302, ...).

| id | slug | working title | category | order | accent | featured | related (id) | related label | status |
|---|---|---|---|---|---|---|---|---|---|
| 2 | job-search-agent | Job Search Agent (n8n workflow) | automation | 2 | `#B45309` | no | 8 | What came from this | required (P2) |
| 8 | handyman-agent | Handyman Agent (n8n workflow) | automation | 3 | `#B45309` | no | 2 | How I got here | required (P2, second n8n agent) |
| 3 | langchain-agent | LangChain Agent (TBD at intake) | agent | 4 | `#047857` | no | | | required (P3) |
| 4 | ai-studio-media | Google AI Studio Media Project (TBD at intake) | media | 5 | `#BE185D` | no | | | required (P4) |
| 5 | ml-scikit-learn | Machine Learning: Digits and Game Ratings | ml | 6 | `#1D4ED8` | no | | | required (P5) |
| 7 | pickleball-league | Waco Regional Pickleball League App | web | 7 | `#0E7490` | yes | | | required (P6, see `shared/assignment.md`) |

**P1 (Chatbot Project) is not a row here.** It's the Chatbase assistant on every page of the site, built in build stage 10, with no project page. Id 1 is retired and never reused.

**The Learning Log is not a row here either** (Dec 10 decision): Pickleball is the site's one web development project. Id 6 is retired and never reused.

## Notes

- **n8n (ids 2 and 8), decided Dec 10:** two pages. Job Search Agent came first; Handyman Agent built on it. Each page links to the other at the bottom: Job Search says "What came from this" (to Handyman), Handyman says "How I got here" (to Job Search).
- **Featured:** the home page shows up to 3. Pickleball is featured; pick up to two more after intake (whichever projects I can demo best).
- **Order:** follows the assignment's list. Change freely; only the `order` column moves.
- **`course_label` for every project (Dec 10 decision):** "Artificial Intelligence: Principles and Applications". No Campus SkillSwap mention on the Pickleball page.
- **Accents:** category defaults from `_config/design-system.md`.
