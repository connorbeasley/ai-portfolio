# Project Registry

One row per project. The `id` is the fixture primary key and never changes once loaded. Screenshot ids are `id * 100 + n` (project 3's screenshots are 301, 302, ...).

| id | slug | working title | category | order | accent | header_style | featured | related (id) | status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | monopoly-assistant | Mr. Monopoly's Assistant | chatbot | 1 | `#B91C1C` | deed-card | yes | | required (P1) |
| 2 | n8n-agents | n8n Agent Workflows (TBD at intake) | automation | 2 | `#B45309` | standard | no | | required (P2) |
| 3 | langchain-agent | LangChain Agent (TBD at intake) | agent | 3 | `#047857` | standard | no | | required (P3) |
| 4 | ai-studio-media | Google AI Studio Media Project (TBD at intake) | media | 4 | `#BE185D` | standard | no | | required (P4) |
| 5 | ml-scikit-learn | Machine Learning Project (TBD at intake) | ml | 5 | `#1D4ED8` | standard | no | | required (P5) |
| 6 | learning-log | Learning Log | web | 6 | `#0E7490` | standard | no | 7 | required (P6, Campus SkillSwap) |
| 7 | pickleball-league | Waco Regional Pickleball League App | web | 7 | `#0E7490` | standard | yes | 6 | extra |

## Notes

- **n8n (id 2):** I built two n8n agents. Decide at intake: one page covering both (simplest, fills P2), or two pages (the stronger one keeps id 2, the other becomes id 8 as an extra).
- **Featured:** the home page shows up to 3. Pick a third after intake (whichever project I can demo best).
- **Order:** follows the assignment's list. Change freely; only the `order` column moves.
- **Learning Log `course_label`:** "Django Project, Part 1 (Campus SkillSwap assignment)". Pickleball: "Django Project, Part 2".
- **Accents:** category defaults from `_config/design-system.md`, except Monopoly (red for the deed-card look, 6.5:1 with white).
