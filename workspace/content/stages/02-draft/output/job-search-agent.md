# Draft: job-search-agent
Status: approved
Registry id: 2

## title
Job Search Agent (n8n workflow)

## course_label
Artificial Intelligence: Principles and Applications

## summary
An n8n AI agent that searches live job listings for college students and saves every match to a Google Sheet.

## business_problem
College students looking for jobs or internships search listing sites by hand, then copy anything promising into their own tracker.

This agent does both steps from one chat message. It asks for the student's major, interests, and location, searches real US listings through the Adzuna API, and saves each match to a Google Sheet. The same pattern, an AI agent that calls a data source and logs the results, fits many business tasks beyond job searching.

## tools
n8n, claude, ai-agents, workflow-automation, api-integration, prompt-engineering, google-sheets

## key_features
A chat where a student describes the job they want in plain language
Asks for major, interests, and location before searching if they're missing
Searches real US job listings through the Adzuna API and broadens the search on its own when nothing matches
Reports only jobs the API actually returned, never invented ones
Saves every match to a nine-column Google Sheet, updating rows instead of duplicating them
Remembers the conversation so follow-up requests build on earlier ones

## role
I built it solo in n8n as a class assignment. I connected the chat trigger, the AI agent, Claude Haiku 5.5, memory, the Adzuna search tool, and Google Sheets. I wrote the agent's instructions, including when to broaden a search and to never invent jobs. AI helped me write the JavaScript that turns the agent's job list into spreadsheet rows.

## challenge
The hardest part was all the small things I had never done before, like signing in to Google with OAuth and connecting my API key inside the workflow. Getting each node to receive data in the right format took several tries. I also tried an open-source model first before switching to Claude. I worked through it by trial and error, with help from AI.

## lessons_learned
The biggest lesson was to work methodically, one piece at a time. When I asked AI for help, I learned to give it as much context as possible so its help actually fit my workflow. Next time I would keep it simple from the start, skip the open-source model, and plan the workflow more before building.

## image
img/projects/job-search-agent/01-cover.png

## image_alt
n8n workflow after a successful run: a chat trigger feeds an AI agent with a Claude model, memory, and an Adzuna job search tool, and 8 jobs flow into a Google Sheet

## screenshots
| order | image | alt_text | caption |
|---|---|---|---|
| 1 | img/projects/job-search-agent/02-workflow.png | The Job Search Agent workflow in n8n's editor, showing each node from the chat trigger to the Google Sheets step | The workflow in n8n's editor. The agent's model, memory, search tool, and output format connect below it. |
| 2 | img/projects/job-search-agent/03-sheet.png | Google Sheet with eight job rows, including private credit and private equity roles in Charlotte and Dallas, under columns for job ID, title, company, location, salary, link, and posted date | The Google Sheet after asking for entry-level private equity or private credit roles in Charlotte or Dallas: eight jobs, one row each. |

## github_url

## demo_url

## demo_label

## demo_note

## date_completed
2026-10-01

## Interview prep
### 30-second pitch
For a class assignment, I built a job-search agent in n8n without writing an app. A student types what they're looking for, and an AI agent running on Claude asks for their major and location, searches real listings through the Adzuna API, and saves every match to a Google Sheet. If the first search finds nothing, it broadens on its own. It became the starting point for my Handyman Agent.

### Likely questions
| Question | Answer notes (bullets, my facts only) |
|---|---|
| How much of this did AI do, and can you explain it? | I built the workflow and wrote the agent's instructions myself; AI helped write the JavaScript in the Code node. I can walk through every node and what it passes to the next. |
| What does each piece do? | Chat trigger takes the message; the AI Agent (Claude Haiku 5.5) decides what to search; Simple Memory keeps the conversation; the HTTP Request tool calls Adzuna; the Structured Output Parser forces a reply plus a jobs list; the Code node splits jobs into rows; Google Sheets appends or updates by Job ID; Edit Fields pulls out the summary sentence for the chat. |
| What was the business value? | It taught me how workflows work at a basic level, and the same pattern (agent plus data source plus log) extends to bigger projects. |
| What would you change? | Keep it simple from the start (no open-source model) and plan more before building. |
| What was hardest? | First-time setup: Google OAuth, connecting my API key, and getting data in the right format for each node. Solved by trial and error with help from AI. |
| How do you stop it from making up jobs? | The instructions say to only include listings the tool returned and never invent jobs; the output parser forces a fixed format; and the sheet only gets what the agent returned. |
| Why did the chat say "Error in workflow" in your screenshot? | Every node succeeded and 8 jobs reached the sheet; the chat message is n8n's chat display, not the agent. (Check this before the interview so you can explain it.) |

### Things to show live
- The workflow canvas (screenshot or n8n on my laptop): walk left to right through the nodes.
- The Google Sheet with rows lined up under the headers.

### Weak spots to be ready for
- No public demo: it runs on my computer; screenshots show it working.
- The "Error in workflow" message in the chat panel of the run screenshot.
- In the sheet screenshot, the Description column shows dates instead of descriptions (it repeats Posted). Honest answer: the job data reached the sheet, but one field's mapping didn't come through right; I'd fix the description value in the agent's output or the Code node.
- The JavaScript was AI-assisted: know what it does (turns the agent's jobs list into one row per job).
