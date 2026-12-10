# Intake: job-search-agent
Status: complete
Registry id: 2
Last updated: 2026-12-10

## Source inventory
| File | What it is | Use for |
|---|---|---|
| `raw/job-search-agent/job-search-agent-workflow.json` | n8n workflow export (Google Sheet ID redacted; no API keys in the export, credentials are stored in n8n) | Nodes, system prompt, tool setup, model, sheet columns |
| `raw/job-search-agent/job-search-canvas.png` | Editor view of the workflow before a run | Screenshot (how it's built) |
| `raw/job-search-agent/job-search-sheet.png` | Google Sheet after the prompt "Search for entry level private equity or private credit roles in either Charlotte, North Carolina, or Dallas, Texas": 14 rows (Selby Jennings, Corient, Cresset Capital, McGuireWoods, Fortress Investment Group, Truist, LP Analyst, Goldman Sachs, Hemans., Deloitte, Barings) with every column filled in, including Description. Replaced Dec 10 after I fixed the Description field, which an earlier run filled with dates | Screenshot (assignment step 4) |
| `raw/job-search-agent/job-search-run.png` | The same workflow after a successful run: green checks, "8 items" into the sheet, the agent's output panel with its reply | Screenshot (proof it ran) |
| Chat with me, Dec 10 | Assignment, my part, my answers | Facts, "In my words" |

## Original assignment
Use n8n to build a "no code" AI agent that helps search for jobs. The submission was a screen recording of the workflow running: 1) a blank Google spreadsheet, 2) running the workflow by prompting the chat bot, 3) the execution of each step of the workflow, 4) the Google spreadsheet with data lining up with the headers. More instruction was given in class. (me, Canvas)

## Facts
- What it is: An n8n workflow with an AI agent that searches real job listings for a college student and saves the matches to a Google Sheet. (workflow JSON)
- Who it's for (real or intended user): College students looking for jobs or internships. The agent's instructions call it "a career-search assistant for college students." (workflow JSON)
- Real client or class scenario: Class assignment. (me)
- How it works:
  1. A student types a request in n8n's chat ("When chat message received").
  2. The AI Agent (Claude Haiku 5.5 through the Anthropic Chat Model node, with Simple Memory for the conversation) asks for major, interests, and location if they're missing.
  3. The agent calls the Adzuna jobs API through an HTTP Request tool, filling in the search terms itself: `what` for the main 2 to 3 keywords, `what_or` to broaden if nothing comes back, `what_phrase` only for an exact title, `where` for the city or state, 10 results per page.
  4. A Structured Output Parser makes the agent answer in a fixed JSON shape: a one-sentence `reply` plus a `jobs` list (id, title, company, location, link, salary min and max, posted date, description).
  5. A JavaScript Code node turns the jobs list into one row per job.
  6. Google Sheets "Append or update row" writes each job to the sheet, matching on Job ID so a job found twice updates its row instead of duplicating it.
  7. An Edit Fields node pulls out the agent's short summary sentence so the chat shows a readable reply; the job data goes to the spreadsheet separately. (workflow JSON, me)
- Features:
  - Chat interface: the student describes what they want in plain language (workflow JSON)
  - Asks for major, interests, and location before searching if they're missing (workflow JSON, system prompt)
  - Searches live US job listings through the Adzuna API (workflow JSON)
  - Broadens the search on its own when the first search finds nothing (workflow JSON, system prompt; seen in the run screenshot)
  - Only reports jobs the API actually returned; told never to invent jobs (workflow JSON, system prompt)
  - Saves every match to a Google Sheet with nine columns, without duplicate rows (workflow JSON)
  - Remembers the conversation so follow-up requests build on earlier ones (Simple Memory node)
- Tools (skill slugs): n8n, claude, ai-agents, workflow-automation, prompt-engineering, api-integration, google-sheets (workflow JSON, me)
- Numbers or evidence: 10 nodes. In the run screenshot, the agent searched for "entry private equity" and "entry private credit," found nothing in either city, broadened the search, and wrote 8 jobs to the sheet (including a Private Credit Analyst listing in Charlotte). AI Agent step: success in 7.5 seconds. (workflow JSON, run screenshot)
- Repo link: none
- Demo link: none. It runs on my own computer (localhost:5678), so the page relies on screenshots.
- Solo or team; my part: Solo. I built the workflow and wrote the agent's instructions; AI helped me write the JavaScript in the Code node. (me)
- Date completed (month and year): October 2026 (me)
- Is it still live and working today: It runs locally in n8n on my computer; not public. (screenshot)
- Course label: "Artificial Intelligence: Principles and Applications" (registry decision)
- Related project: Handyman Agent (n8n workflow) came from this one. Page footer: "What came from this" linking to it. (me)

## In my words
(My answers exactly as I gave them. Do not edit.)
- Why this matters to a business: I think a business would care because doing this helped me understand how creating workflows works at a basic level which can be extended to larger scope projects with a foundational understanding that was built with this exercise.
- The hardest part: I think the hardest part was all of the little things that I had never done like using Google OAuth and connecting my API key through this type of workflow.
- How I solved it (or what I'd still fix): I solved it through trial and error as well as with help from AI.
- What I learned: The most important thing I learned was just to be methodical with how I'm working and when using AI for help, to make sure to give it as much context as possible so that it can help you properly.
- What I'd do differently next time: If I were to do it again, I'd just try to keep it simple (avoid open-sourced models), and take the time to plan it even better than I did.
- Other issues I ran into (me): plenty of issues with authorizations, understanding how to connect things within the software, trying to use an open-sourced model, formatting the data properly for each node to receive.

## Screenshots
| Raw file | New name | Shows | Alt text draft |
|---|---|---|---|
| `job-search-run.png` | 01-cover.png | The workflow after a successful run | n8n workflow after a successful run: a chat trigger feeds an AI agent with a Claude model, memory, and an Adzuna job search tool, and 8 jobs flow into a Google Sheet |
| `job-search-canvas.png` | 02-workflow.png | The workflow in the editor | The Job Search Agent workflow in n8n's editor, showing each node from the chat trigger to the Google Sheets step |

## Gaps
- [x] Google Sheet screenshot added Dec 10, then replaced with the version after I fixed the Description field.
- [x] Raw workflow JSON re-exported Dec 10 from the n8n Docker container (current version, after the Description fix; Sheet ID redacted).
- [ ] Featured on the home page? (Pickleball is featured; up to two more.) Non-blocking.
