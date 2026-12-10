# Draft: handyman-agent
Status: approved
Registry id: 8

## title
Handyman Agent (n8n workflow)

## course_label
Artificial Intelligence: Principles and Applications

## summary
A multi-agent n8n workflow that turns a handyman customer's request into an itemized quote and three proposed appointment times, sent by email.

## business_problem
A handyman company gets requests written in customers' own words, and someone has to turn each one into a service, a priced quote, and times that fit. Done by hand, that is the same work repeated for every request, with a chance of a math or scheduling mistake each time.

In this class exam scenario, four AI agents do those steps automatically, with prices pulled from a Google Sheet the owner can edit and the math done in code. When a request is unclear or a time doesn't work, the workflow emails the owner instead of guessing. The same approach fits any business that answers the same kind of request over and over.

## tools
n8n, claude, ai-agents, workflow-automation, api-integration, prompt-engineering, google-sheets

## key_features
A Google Form where customers describe the job in their own words
Four Claude agents for intake, pricing, scheduling, and the customer email, each with one job
Matches free-text requests to the service catalog and never invents a service or price
Quote math done in code from Google Sheets prices, so changing a price changes the next quote
Three proposed times that follow the urgency window, marked as not yet booked
Emails the owner instead of guessing when a request is unclear or a time conflicts

## role
I built it solo as my mid-term exam. The assignment set the four agents, pricing kept in Google Sheets, and the quote math in a Code node, but left how the pieces connect up to us, and I worked that out using an AI plan that I orchestrated. I used Claude instead of the OpenAI models the examples assumed. AI helped me write the JavaScript that calculates the quote.

## challenge
The hardest part was grasping the scope of the requirements and making sure all the little pieces fit together. Compared with my Job Search Agent, Gmail access and multiple agents were new, and the whole workflow took more time to plan, build, and test. I also had to test each scenario to make sure it covered everything it was supposed to. I solved it through manual testing and by having AI run diagnostics with me.

## lessons_learned
I learned how to build a more advanced workflow that expands on my first n8n project, and I think it's a more realistic view of something a business could use, with room to expand even further. With this kind of software, taking your time matters, because you can't afford to make a mistake and fix it later down the line. Next time I would plan more before building.

## image
img/projects/handyman-agent/01-cover.png

## image_alt
Quote email from the Handyman workflow for a faucet repair: $75 base price, $0 travel fee, $100 high urgency fee, $175 total, and three proposed times on December 11, 2026

## screenshots
| order | image | alt_text | caption |
|---|---|---|---|
| 1 | img/projects/handyman-agent/02-form.png | The Handyman Services Request Form in Google Forms, with required fields for customer name, email address, and phone number | Requests start here. Each form response lands as a new row in a Google Sheet, which starts the workflow. |
| 2 | img/projects/handyman-agent/03-workflow.png | The Handyman workflow in n8n: a request moves through intake, pricing, scheduling, and communications agents to a Gmail step, with branches that email the owner | The full workflow. The two branches near the top email the owner when a request is unclear or a time conflicts. |
| 3 | img/projects/handyman-agent/04-run.png | n8n executions view showing a Dec 10 run that succeeded in 32.4 seconds, with the Communications Agent's output for the faucet repair quote email | A successful run on Dec 10, 2026: from form response to sent email in about 32 seconds. |

## github_url

## demo_url

## demo_label

## demo_note

## date_completed
2026-10-01

## Interview prep
### 30-second pitch
For my mid-term, I built a multi-agent workflow in n8n for a handyman company. A customer describes the job in a Google Form, and four Claude agents take it from there: one figures out the service, one prices it, one proposes three times, and one writes the email that Gmail sends. Prices live in a Google Sheet and the math runs in code, so the quote is exact. It grew out of my Job Search Agent.

### Likely questions
| Question | Answer notes (bullets, my facts only) |
|---|---|
| How much of this did AI do, and can you explain it? | The assignment set the four agents, Sheets pricing, and Code node math; I worked out how they connect using an AI plan I orchestrated. AI helped write the Calculate Quote JavaScript. I can explain each agent's job and what it passes on. |
| Why do the math in code instead of letting the AI do it? | The assignment required reliable arithmetic, not LLM guessing. Calculate Quote looks up base price, travel fee by ZIP (with a default row), and urgency fee, adds them, and stops with a clear error if a lookup fails. The Pricing Agent is told never to change or round those numbers. |
| What happens if a request is vague or doesn't match a service? | The Intake Agent flags it, and the workflow emails the owner for clarification instead of quoting. Same for a schedule conflict (date in the past or outside the urgency window). |
| How would the owner change a price? | Edit the Service_Prices tab in Google Sheets. Nothing in the workflow changes; the next quote uses the new price (the exam's dynamic pricing test). |
| What was hardest? | Grasping the scope and making the pieces fit together; Gmail and multiple agents were new. Solved by manual testing and AI diagnostics. |
| What would you change? | Take my time and plan more; with this kind of software, mistakes are hard to fix later. |
| What carried over from Job Search? | Agent building, the overall workflow design, Google OAuth, and structured output parsers for each agent. |
| Why Claude instead of OpenAI? | The exam allowed any supported LLM; all four agents run on Claude Sonnet 4.6. (Have a one-line reason ready.) |

### Things to show live
- The workflow canvas: walk left to right through the four agents and the two owner-email branches.
- The Google Sheet tabs (Service_Prices, Travel_Fees, Urgency_Fees), and how a price change flows into the next quote.
- The quote email and the Calculate Quote code.

### Weak spots to be ready for
- The run on the page is a faucet repair ($175), not one of the exam's required tests (Test 1 was faucet replacement, $220). Know your test results.
- High urgency means within 24 hours. The request came in Dec 10 around 4:32 PM, and Option 3 is Dec 11 evening (5 to 8 PM), which starts just after 24 hours. Check how the Scheduling Agent's rules treat that.
- The executions list in the run screenshot shows earlier errors that day: be ready to say they were test runs and what went wrong.
- The run screenshot shows the version name "Pleasebethefinalversion."
- No public demo: it only runs while n8n is running on my computer.
- The JavaScript was AI-assisted: know what Calculate Quote does line by line at a high level.
