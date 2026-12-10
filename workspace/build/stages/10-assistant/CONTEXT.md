# Build 10: Site Assistant

Adds the assignment's P1 Chatbot Project: a Chatbase assistant that sits as a chat bubble in the corner of every page, like my professor's example site (https://allaboutmeproject.onrender.com/). It answers professionally relevant questions about me, explains anything on the site, and helps visitors find their way around.

Numbered 10 because it was added on Dec 9. Run it after the projects are loaded (and builds 04 to 06 are done), and before `build 08 rehearsal`. That way the knowledge file covers every page in one upload, and the rehearsal tests the bubble. Render isn't needed: the bubble works on the local site too.

## Inputs

| Source | File/Location | Section/Scope | Why |
|---|---|---|---|
| Reference | `references/assistant-spec.md` | Full file | What to write, how to embed, test questions |
| Config | `../../../_config/owner.md` | Full file | First source of facts about me |
| Resume | `static/files/connor-beasley-resume.pdf` | Full file | Second source of facts about me |
| Config | `../../../_config/voice-rules.md` | "Hard constraints", "Register by page" | Bot instructions, welcome message, starters |
| Config | `../../../_config/code-conventions.md` | "Code Rules" (rule 6), "Testing" | The embed exception, tests |
| Reference | `../03-layout/references/layout-spec.md` | "head", "Navbar" | Where the snippet goes; the page list |
| Data | `portfolio/fixtures/project-*.json` | `title`, `slug`, `summary`, `category`, `course_label`, `tools`, `is_published` | "Projects" section of the knowledge file (only what's on the site) |
| Assignment | `../../../shared/assignment.md` | P1 | The requirement |

## Process

1. Write `workspace/assistant/knowledge.md` per the spec. Checkpoint: show me; I correct facts.
2. Write `workspace/assistant/bot-setup.md` (bot name, instructions, welcome message, starters, appearance, settings). Checkpoint: show me.
3. I build the bot in Chatbase from `bot-setup.md`, upload `knowledge.md`, and paste the embed snippet from Chatbase into chat. Claude never signs in to Chatbase.
4. Paste the snippet into `base.html` as the last thing before `</body>`, exactly as given, under a one-line comment. Add the test.
5. Run the site locally and check the bubble on every page. I ask the bot the test questions.
6. Run the audit. Write `output/stage-notes.md`. Commit `build 10: site assistant`. Stop.

## Audit

| Check | Pass condition |
|---|---|
| Facts | Every fact in `knowledge.md` appears in `owner.md`, the resume, or a loaded project fixture |
| Nothing private | `knowledge.md` has no interview prep, intake notes, gaps, or weak spots, and no phone number |
| Scope | The instructions keep the bot to professional topics and the site; it says it doesn't know instead of guessing, and points to my email |
| Voice | `knowledge.md`, instructions, welcome message, and starters pass every voice-rules hard constraint |
| Every page | The bubble appears on Home, Projects, Skills, Resume, About, Contact, a project page (once one exists), and the 404 page. `500.html` is left out on purpose |
| Phone | At 375px wide, the bubble doesn't block the menu button, nav links, or page buttons |
| Answers | The bot passes every test question in the spec |
| Embed only | The snippet is the only change to `base.html`; no other script is added |
| Tests | A test confirms a page includes the Chatbase script; `python manage.py test` passes |

## Outputs

| Artifact | Location | Format |
|---|---|---|
| Knowledge file | `workspace/assistant/knowledge.md` | Markdown, uploaded to Chatbase |
| Bot setup guide | `workspace/assistant/bot-setup.md` | Markdown |
| Embed | `portfolio/templates/portfolio/base.html` | Chatbase snippet |
| Test | `portfolio/tests.py` | Django test |
| Stage notes | `output/stage-notes.md` | Format in `../../CONTEXT.md` |
