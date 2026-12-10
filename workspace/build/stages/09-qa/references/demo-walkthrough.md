# Demo Walkthrough Template

Fill this into `output/demo-walkthrough.md`. Target: 5 to 7 minutes, then questions. Talking points are prompts for me, not a script to read.

## 0. Before they arrive
- Site open and awake, GitHub repo in a second tab, every demo opened once today.

## 1. Home (30 seconds)
- Who I am in one sentence (from `owner.md` headline).
- "Every project here has the business problem, my role, the hardest part, and what I learned."
- Point out the chat bubble: "You can also ask my assistant anything about my experience or this site." Ask it one question live.

## 2. The project I lead with (2 minutes)
- Project: <pick the strongest; default Pickleball or whichever I can explain best>
- Problem in one sentence:
- Show: <the one screen that proves it works>
- Hardest part:
- What I'd do next:

## 3. Two or three quick hits (1 minute each)
For each: project, problem, one thing to show, one lesson.

## 4. How I built this site (1 minute)
- Django: Project and Skill models, function-based views, templates, login for drafts.
- Content lives in fixtures in git, loaded on every deploy, because Render's free disk resets.
- The assistant is a Chatbase bot embedded on every page. Its knowledge file is built from the same facts as the site, so the two never disagree.
- Built with Claude Code using a staged workspace (this repo's `workspace/` folder): specs first, one stage at a time, tests each stage.

## 5. Likely questions (fill from each project's "Interview prep")
| Question | My answer in one or two sentences |
|---|---|
| How much of this did AI write, and can you explain it? | |
| What would you do differently? | |
| Which project would a business actually pay for, and why? | |
| <project-specific questions> | |
