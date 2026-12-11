# Demo Walkthrough (5 to 7 minutes, then questions)

Talking points, not a script. Site: https://connor-beasley-ai-portfolio.onrender.com/

## 0. Before they arrive (10 minutes early)
- Open the live site to wake it up (free tier sleeps; first load can take up to a minute). Click every project page once.
- Second tab: the GitHub repo (github.com/connorbeasley/ai-portfolio).
- Open both Colab notebooks and sign in to Google. LangChain: check `ANTHROPIC_API_KEY` is in Secrets with notebook access on.
- Ask the chat bubble one question. Check Chatbase message credits.
- Pickleball demo: restart its Render service so the demo data is fresh.

## 1. Home (30 seconds)
- "I'm a Baylor student triple majoring in Finance, MIS, and International Business, graduating May 2027. I want to work in private equity or private credit on AI implementation."
- "Every project here has the business problem, my role, the hardest part, and what I learned."
- Open the chat bubble: "You can ask my assistant anything about my experience or this site." Ask: "What kind of job is Connor looking for?"

## 2. Lead project: Handyman Agent (2 minutes)
- Problem: a handyman company turns every customer's free-text request into a service, a price, and times by hand.
- Show: the workflow screenshot, then the quote email ($75 + $0 + $100 = $175, three proposed times).
- Point: four Claude agents, each with one job; prices live in Google Sheets and the math runs in code, so the quote is exact and a price change needs no code change.
- Hardest part: grasping the scope and making the pieces fit; Gmail and multiple agents were new. Solved with manual testing and AI diagnostics.
- Then click "How I got here" to the Job Search Agent in one sentence: my first n8n agent, searching live job listings into a Google Sheet.

## 3. Quick hits (about 1 minute each)
- **Machine Learning:** click "Run it in Colab", Runtime > Run all. Digits 97.78%, game ratings 82% on 500 unseen games. Lesson: training data quality drives everything.
- **LangChain Chatbot:** run it in Colab and ask a follow-up to show memory. Story: testing in Colab found a bug (replies printed a raw list when Claude thought first); a one-word fix (`.text`).
- **Homecoming:** "Watch the trailer" (let it play, 30 seconds). I developed the movie idea and helped make the character images; the hard part was keeping our faces consistent. The red X kept landing on Ryan until we described Nate by look and position.
- **Pickleball (if time):** live demo; I translated a real director's nontechnical requests into specs and built it with Claude Code.

## 4. How I built this site (1 minute)
- Django: Project, Skill, and Screenshot models; function-based views; templates; login so staff can preview drafts and fix text.
- Content lives in fixtures in git and loads on every deploy, because Render's free disk resets. Adding a project is content only, no code.
- The assistant is a Chatbase bot on every page; its knowledge file comes from the same facts as the site.
- Debugging story: the bubble was missing on one page because a skill card had `id="chatbase"`, which the browser turned into `window.chatbase` and broke the script. Prefixing ids fixed it, and a test guards it.
- Built with Claude Code from a staged workspace: specs first, one stage at a time, tests every stage (55 tests).

## 5. Likely questions
| Question | My answer in one or two sentences |
|---|---|
| How much of this did AI write, and can you explain it? | AI helped write code (Claude Code for the sites, AI-assisted JavaScript in n8n), but I planned each piece, reviewed every plan, and tested it. I can walk through how each project works and why it's built that way. |
| What would you do differently? | Plan more up front and take my time; on the Pickleball app I'd record the client meeting so nothing got lost in my notes. |
| Which project would a business actually pay for? | The Handyman Agent: it automates a repetitive, real process (quotes and scheduling) with exact pricing a business controls in a spreadsheet. |
| Handyman: why do the math in code? | LLMs can make arithmetic mistakes; a Code node adds base, travel, and urgency fees from the sheets, and the AI only formats the result. |
| Machine Learning: why is game ratings lower than digits? | Neighboring ratings like Teen and Mature get mixed up most (26 of 90 Mature games predicted Teen); the digits model was the class walkthrough on cleaner data. |
| LangChain: is it really an agent? | It uses LangChain's agent setup but has no tools yet, so it chats and remembers; adding tools would let it act. |
| Homecoming: what was your part? | I developed the whole movie idea, helped create the character images, and helped guide the posters; it was a team of four. |
| Why Claude instead of OpenAI? | The assignments allowed any supported model; I used Claude across my agents. |

## Weak spots (know these cold)
- Handyman: the run on the page is a faucet repair ($175), not the exam's Test 1; check the 24-hour window on Option 3.
- Job Search: the "Error in workflow" message in the chat panel of the run screenshot.
- Machine Learning: the digits numbers match the class slides because that part was the walkthrough.
- LangChain: no tools; needs my API key in Colab.
- Homecoming: confirm which AI tools each teammate used; don't bring up the grade or investment results.
