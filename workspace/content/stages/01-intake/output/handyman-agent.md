# Intake: handyman-agent
Status: complete
Registry id: 8
Last updated: 2026-12-10

## Source inventory
| File | What it is | Use for |
|---|---|---|
| `raw/handyman-agent/handyman-workflow.json` | n8n export from my `n8n-class` Docker container, Dec 10 (Google Sheet IDs and my personal email redacted; no API keys) | Nodes, agent prompts, models, quote code, email templates |
| `raw/handyman-agent/handyman-canvas.png` | The full 23-node workflow in the editor | Screenshot |
| `raw/handyman-agent/handyman-run.png` | n8n executions view, Dec 10, 2026: run ID 1024 succeeded in 32.4 seconds; Communications Agent output shows the quote email; earlier test runs that day listed with errors and successes | Screenshot (proof it ran) |
| `raw/handyman-agent/handyman-email.png` | The customer email from that run, received Dec 10, 2026, 4:32 PM (my personal Gmail address hidden) | Cover screenshot |
| `raw/handyman-agent/handyman-form.png` | The "Handyman Services Request Form" in Google Forms: Customer Name, Email Address, Phone Number shown, all required (signed-in account line hidden) | Screenshot (where a request starts) |
| Google Form link (pasted Dec 10) | The live form; submitting it adds a row that starts the workflow when n8n is running | Possible demo link (my decision) |
| `raw/handyman-agent/assignment-page-1.png` to `-5.png` | The full exam instructions I actually used (5 pages) | Original assignment, test scenarios |
| Assignment text (pasted Dec 10) | A shorter summary of the same exam; superseded by the 5 pages | Not used where they differ |
| Chat with me, Dec 10 | My part, my answers | Facts, "In my words" |

## Original assignment
Mid-term exam: complete the Multi-Agent Handyman Workflow begun in class, showing how multiple AI agents cooperate on a real customer request. No step-by-step instructions on purpose: design, build, test, and explain. OpenAI or another supported LLM allowed. AI expected as a development partner (planning, agent instructions, JavaScript for Code nodes, troubleshooting), but not pasted blindly. (assignment pages 1 to 5)
- Flow: Google Form → Customer_Requests tab → Google Sheets Trigger → Intake Agent → Pricing Agent (Google Sheets price lookups) → Scheduling Agent → Communications Agent → Gmail.
- Google Form fields: name, email, phone, service address, ZIP, free-text description (no service dropdown: the Intake Agent must infer the service), requested date, preferred time (morning/afternoon/evening), urgency (High within 24 hours, Medium within 48, Low within 3 to 4 days).
- One spreadsheet with four tabs: Service_Prices (15 services, S001 to S015, $65 to $200), Travel_Fees (76706 $0, 76708 $10, DEFAULT $20), Urgency_Fees (High $100, Medium $50, Low $0), Customer_Requests. Pricing must live in Sheets, not in code or prompts, so changing a price changes future quotes.
- Intake Agent: interpret the description, pick the catalog service, structure the details; flag unclear or unmatched requests and email me instead of inventing a price; keep the original description.
- Pricing Agent: Total = Base + Travel + Urgency, with reliable arithmetic (a Code node), never LLM guessing; itemized breakdown.
- Scheduling Agent: three proposed slots from the requested date, preferred time, and urgency window; not bookings; flag or rule-handle conflicts and email me when needed.
- Communications Agent: concise professional email with the service, itemized quote, and three proposed times; no invented details; never promise a booking. Gmail sends it to the form's email.
- Required tests: High urgency faucet replacement ($120 + $0 + $100 = $220), Medium ceiling fan installation ($150 + $10 + $50 = $210), Low door lock replacement ($85 + $20 + $0 = $105), and a dynamic pricing test (change Faucet Replacement to $150, resubmit Test 1, total $250, no workflow changes).
- Submission: screen recording with face visible explaining the design, each agent, the code, problems and fixes, and running every test from form submission to Gmail. Graded on functionality, multi-agent design, natural-language interpretation, data flow, business logic, maintainability, explanation, and problem solving.

## Facts
- What it is: A multi-agent n8n workflow for a handyman company. A customer's request goes through four Claude agents (intake, pricing, scheduling, communications) and ends as a quote email with three proposed appointment times, sent through Gmail. (workflow JSON)
- Who it's for (real or intended user): A handyman company owner and their customers, who submit requests through a Google Form. (assignment)
- Real client or class scenario: Class scenario, mid-term exam. (assignment)
- How it works:
  1. A customer submits the Google Form; the response lands as a new row in the "Customer_Requests" tab, which the Google Sheets Trigger watches. (assignment, workflow JSON)
  2. The service catalog is read from the "Service_Prices" sheet and combined into one list.
  3. **Intake Agent** matches the customer's own words to the single best active service, never inventing a service or price. If the request is vague, covers unrelated jobs, or matches nothing, it flags it, and the workflow emails the owner for clarification instead of continuing.
  4. Travel and urgency fees are read from the "Travel_Fees" and "Urgency_Fees" sheets. A **Calculate Quote** JavaScript step looks up the service, the travel fee by ZIP (with a default row), and the urgency fee, and adds them up; it stops with a clear error if any lookup fails.
  5. **Pricing Agent** receives those verified figures and is told never to change, recalculate, or round them; it writes an itemized breakdown.
  6. **Scheduling Agent** proposes exactly three slots (morning 8 to 12, afternoon 12 to 5, evening 5 to 8), at least 2 hours out and within the urgency window (high 24 hours, medium 48 hours, low 3 to 4 days), with the customer's requested slot first when it's valid. If the request is in the past or outside the urgency window, the workflow emails the owner about the conflict.
  7. **Communications Agent** writes a plain-text email in a fixed layout (greeting, service, quote breakdown, three proposed times marked "nothing is booked yet"), told not to invent details or promise availability.
  8. **Gmail** sends it to the customer's email address.
- Features (one per line):
  - Four separate Claude agents, each with one job and its own structured output format (workflow JSON)
  - Matches free-text requests to a service catalog by meaning, only from active services (workflow JSON)
  - Emails the owner instead of guessing when a request is unclear or a schedule conflicts (workflow JSON)
  - Quote math done in code from price sheets; the AI only formats the numbers (workflow JSON)
  - Three proposed appointment times that follow urgency and time-window rules (workflow JSON)
  - Customer email with an itemized quote, sent automatically through Gmail (workflow JSON)
- Tools (skill slugs): n8n, claude, ai-agents, workflow-automation, prompt-engineering, api-integration, google-sheets (workflow JSON)
- Run on the page (Dec 10, 2026): a request from a test customer named "Testing" was matched to Faucet Repair. Quote: $75 base + $0 travel + $100 high urgency = $175. Proposed times: December 11, 2026, morning, afternoon, and evening, marked "nothing is booked yet." The run succeeded in 32.4 seconds; the Communications Agent step took 3.1 seconds. This was not one of the exam's required test cases. (run and email screenshots)
- Numbers or evidence: The urgency and travel fees match the assignment's tables (fixed fees from the sheets, total = base + travel + urgency in the Code node). 23 nodes; 4 AI agents, each on Claude Sonnet 4.6 with its own output parser; 4 Google Sheets tabs read; 3 Gmail send nodes; 2 decision points. Workflow created and last updated Oct 18, 2026; still active. (workflow JSON)
- Repo link: none
- Demo link: none (runs in n8n on my computer)
- Solo or team; my part: Solo (individual exam). The assignment set the four agents, the Sheets-based pricing, and arithmetic in a Code node; it left how the pieces connect to us, and I worked that out using an AI plan that I orchestrated. The JavaScript in Calculate Quote was AI-assisted. Claude (Anthropic) instead of the OpenAI the examples assumed. (me, assignment)
- Date completed (month and year): October 2026 (workflow JSON)
- Is it still live and working today: Active in n8n on my computer; not public. (workflow JSON)
- Course label: "Artificial Intelligence: Principles and Applications" (registry decision)
- Related project: Job Search Agent (n8n workflow). Page footer: "How I got here" linking to it. (me)
- How it built on Job Search (me): gmail access was new as well as multiple agents. It was also just generally more complex and so it took not only more time to plan, but build and test as well. The same critical thinking skills from the job search agent carried over as well as the way we build agents and the general workflow "flow" / design, as well as the Google OAuth and structured output parsers for each agent.

## In my words
(My answers exactly as I gave them. Do not edit.)
- Why this matters to a business: A business would care because this is a real example of an agents being able to automate a repetitive process to save time. As an AI consultant, or really even anyone starting with AI, I believe the easisest way to provide value is to do something more efficiently by saving time while maintaining or improving accuracy which is what this workflow does and can do for other businesses. This skill is also not limited to a workflow as "simple" as this, even though this isn't necessarily a super super simple workflow by a regular person's standards.
- The hardest part: The hardest part was grasping the scope of the requirements and making sure all the little pieces fit together, as well as testing each scenario to make sure it covered all the scenarios it was supposed to.
- How I solved it (or what I'd still fix): I solved it through manual testing and having AI run diagnostics with me
- What I learned: I learned how to create a more "advanced" workflow that expands on what we learned in the first n8n workflow. I believe that this is a more realistic view of something that could be applied in the real world, even if it could even be expanded even further.
- What I'd do differently next time: I think taking your time is very important because with this type of software, you can't afford to make a mistake then try to fix it later on down the line. I also would just plan more.

## Screenshots
| Raw file | New name | Shows | Alt text draft |
|---|---|---|---|
| `handyman-email.png` | 01-cover.png | The customer email with the quote and three proposed times | Quote email from the Handyman workflow for a faucet repair: $75 base price, $0 travel fee, $100 high urgency fee, $175 total, and three proposed times on December 11, 2026 |
| `handyman-form.png` | 02-form.png | The Google Form customers fill out | The Handyman Services Request Form in Google Forms, with required fields for customer name, email address, and phone number |
| `handyman-canvas.png` | 03-workflow.png | The full workflow | The Handyman workflow in n8n: a request moves through intake, pricing, scheduling, and communications agents to a Gmail step, with branches that email the owner |
| `handyman-run.png` (browser bar cropped) | 04-run.png | A successful execution | n8n executions view showing a Dec 10 run that succeeded in 32.4 seconds, with the Communications Agent's output for the faucet repair quote email |

## Gaps
- [x] Screenshots: run, customer email, and Google Form added Dec 10 (personal Gmail address hidden in each).
- [x] Urgency fee: resolved. The real instructions use fixed fees (High $100, Medium $50, Low $0), which is what the code adds.
- [x] Which run to show: the Dec 10 faucet repair run ($175), the one I captured.
- [ ] Link the live Google Form as a demo? My decision at the draft checkpoint. Non-blocking.
