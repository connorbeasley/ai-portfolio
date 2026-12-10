# Project Registry

One row per project. The `id` is the fixture primary key and never changes once loaded. Screenshot ids are `id * 100 + n` (project 3's screenshots are 301, 302, ...).

| id | slug | working title | category | order | accent | featured | status |
|---|---|---|---|---|---|---|---|
| 2 | n8n-agents | n8n Agent Workflows (TBD at intake) | automation | 2 | `#B45309` | no | required (P2) |
| 3 | langchain-agent | LangChain Agent (TBD at intake) | agent | 3 | `#047857` | no | required (P3) |
| 4 | ai-studio-media | Google AI Studio Media Project (TBD at intake) | media | 4 | `#BE185D` | no | required (P4) |
| 5 | ml-scikit-learn | Machine Learning Project (TBD at intake) | ml | 5 | `#1D4ED8` | no | required (P5) |
| 7 | pickleball-league | Waco Regional Pickleball League App | web | 7 | `#0E7490` | yes | required (P6, see `shared/assignment.md`) |

**P1 (Chatbot Project) is not a row here.** It's the Chatbase assistant on every page of the site, built in build stage 10, with no project page. Id 1 is retired and never reused.

**The Learning Log is not a row here either** (Dec 10 decision): Pickleball is the site's one web development project. Id 6 is retired and never reused.

## Notes

- **n8n (id 2):** I built two n8n agents. Decide at intake: one page covering both (simplest, fills P2), or two pages (the stronger one keeps id 2, the other becomes id 8 as an extra).
- **Featured:** the home page shows up to 3. Pickleball is featured; pick up to two more after intake (whichever projects I can demo best).
- **Order:** follows the assignment's list. Change freely; only the `order` column moves.
- **`course_label` for every project (Dec 10 decision):** "Artificial Intelligence: Principles and Applications". No Campus SkillSwap mention on the Pickleball page.
- **Accents:** category defaults from `_config/design-system.md`.
