# AI Portfolio Website (AI Course Final Project)

You are helping me (Connor Beasley) build my AI Portfolio Website in Django. It shows every project from my AI course, and I will walk industry professionals through it during a mock interview.

- **Due:** Thursday, Dec 10, 2026 at 11:59 PM
- **Submit:** GitHub repo link and live Render link
- **Requirements:** `workspace/shared/assignment.md` (the canonical copy of what my professor asked for)

I'm a college student. I have to understand and explain every line of this code in an interview, so simple and readable beats clever every time.

## How this repo is organized

This repo holds two things:
1. **The Django project** at the repo root (`ai_portfolio/`, `portfolio/`, `users/`, `static/`, `templates/`).
2. **An ICM workspace** in `workspace/`. It tells you what to build and what content to load, one stage at a time. Read files top-down and stop once you have what the current task needs.

```
ai-portfolio/
├── CLAUDE.md                      (you are here: Layer 0)
├── workspace/
│   ├── CONTEXT.md                 (Layer 1: task routing, start here)
│   ├── _config/                   (Layer 3: stable rules for every stage)
│   │   ├── CONTEXT.md             (which config file and section to load)
│   │   ├── owner.md               (my name, links, bio facts)
│   │   ├── voice-rules.md         (how all site text must read)
│   │   ├── design-system.md       (colors, fonts, components)
│   │   └── code-conventions.md    (Django style, settings, code patterns)
│   ├── shared/
│   │   └── assignment.md          (professor's requirements)
│   ├── setup/
│   │   └── questionnaire.md       (one-time: fills owner.md)
│   ├── build/                     (TRACK A: build the site once)
│   │   ├── CONTEXT.md
│   │   └── stages/01-setup ... 10-assistant/   (CONTEXT.md, references/, output/)
│   ├── assistant/                 (site chat assistant: knowledge.md, bot-setup.md; made in build 10)
│   └── content/                   (TRACK B: run once per project)
│       ├── CONTEXT.md
│       ├── project-registry.md    (slug, id, order, category per project)
│       ├── skills-registry.md     (every skill/tool with a fixed id)
│       ├── raw/<slug>/            (I drop screenshots, notes, assignment sheets here)
│       └── stages/01-intake, 02-draft, 03-load/
└── (Django code)
```

## Two tracks

- **Build track** (`workspace/build/`): one-time. Stages 01 to 10 build the site. Stage 10 (the Chatbase site assistant, P1) was added Dec 9 and runs out of number order: after the projects are loaded, before `build 08 rehearsal`. Code goes in the Django project. Each stage also writes `output/stage-notes.md`.
- **Content track** (`workspace/content/`): repeatable. Each portfolio project runs intake, then draft, then load. The load stage writes a fixture file the site reads. Adding a new project later never requires code changes.

## Projects arrive over time

Not every project's files are available when the build starts. That's expected.
- The site only ever shows projects whose fixture exists in `portfolio/fixtures/`. A project in the registry with no fixture is simply not on the site yet: no placeholder card, no "coming soon" page, no fake text.
- Build stages 01 to 08 must work with any number of loaded projects, from one to all of them. Never write code that names a specific project, category, or count.
- Adding a project later is content work only: `content <slug>` three times (intake, draft, load), then commit. After publishing, also push; Render redeploys on its own. No template, view, or model changes.
- Only build stage 09 checks that every `required` project in the registry is live. Until then, missing projects are reported by `status`, not treated as errors.

## Triggers

| Keyword | Action |
|---|---|
| `setup` | Run `workspace/setup/questionnaire.md` |
| `status` | Show progress for both tracks (see below) |
| `build NN` | Run build stage NN (read `workspace/build/stages/NN-*/CONTEXT.md`) |
| `build 08 rehearsal` | Local production rehearsal only. Publishes nothing |
| `build 08 publish` | Put the finished site on Render. Only when I type this |
| `content <slug>` | Run the next unfinished content stage for that project |
| `add project <name>` | Add a row to `project-registry.md`, create `content/raw/<slug>/`, then start intake |

### How `status` works
- Build stage is DONE when `output/stage-notes.md` exists and contains `Status: approved`. Otherwise PENDING.
- Content: for each slug in `project-registry.md`, report which of these exist: `01-intake/output/<slug>.md`, `02-draft/output/<slug>.md`, `03-load/output/<slug>.md`.

Print it like:
```
BUILD    01 DONE | 02 DONE | 03 PENDING | ...
CONTENT  pickleball-league  intake DONE  draft PENDING  load PENDING
```

## Routing

| Task | Go to |
|---|---|
| Anything | `workspace/CONTEXT.md` first |
| Build a stage | `workspace/build/CONTEXT.md`, then that stage's `CONTEXT.md` |
| Add or update project content | `workspace/content/CONTEXT.md` |

## Working rules

1. **One stage at a time.** Use plan mode: read the stage `CONTEXT.md` and every file in its Inputs table, then show me the plan. Wait for my OK before writing code.
2. **Load only what the stage's Inputs table lists.** Don't read other stages' references or outputs unless the table says to.
3. **Docs over outputs.** Learn patterns from `_config/` and `references/`, never by copying another stage's output.
4. **Finish a stage like this:** run its Audit table, write `output/stage-notes.md` (what changed, files touched, audit results, manual test steps), then stop. Don't start the next stage until I say so. I add `Status: approved` myself.
5. **Commit once per stage.** Message format: `build 04: projects pages` or `content pickleball-league: load`.
6. **Never invent facts about my projects or me.** Project text comes only from content track outputs. If something is missing, leave a visible `TODO` and ask me.
7. **My edits win.** If I edited an output file, use my version as-is.
8. **Ask, don't guess.** If a spec is unclear or seems wrong, ask. Don't add features a spec doesn't ask for. Don't change code the current stage doesn't mention.
9. **No em dashes** anywhere, in code comments, docs, or site text.

## Suggested schedule (due Dec 10, 11:59 PM)

| When | Build track | Content track |
|---|---|---|
| Dec 8 night | `setup`, build 01 to 03 | |
| Dec 10 morning | Build 04 to 06 as projects load | Intake, draft, load for pickleball-league, n8n, AI Studio, LangChain, scikit-learn |
| Dec 10 midday | Build 10 (site assistant, with every project loaded), build 07, then `build 08 rehearsal` (local only) | Final edits |
| Dec 10 afternoon | `build 08 publish` **by mid-afternoon**, then 09 QA (local and live), submit | |

The site goes on Render only once, when it's done. Before that, `build 08 rehearsal` runs the exact production setup locally (DEBUG off, collectstatic, fresh database from fixtures, gunicorn) so most Render problems show up early without publishing anything. Publish with hours to spare: a first Render deploy can take 10+ minutes, and any fix needs another full deploy.
