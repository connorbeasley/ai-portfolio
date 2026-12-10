# Site Assistant Spec

## What it is

A Chatbase bot embedded on every page as a chat bubble, the same way my professor's example site does it: Chatbase's embed snippet at the end of the shared base template, so every page gets it automatically. It answers two kinds of questions:
1. **About me**, as long as it's professionally relevant: education, experience, skills, certifications, what roles I'm looking for, interests I list on my resume.
2. **About the site**: what's on each page, where to find something, and what each project is.

In the interview: "The assistant is a Chatbase bot. Its knowledge file is built from the same facts as the site, so the two never disagree."

## Sources, in priority order

1. `_config/owner.md` (including my Dec 9 career goals)
2. My resume (`static/files/connor-beasley-resume.pdf`)
3. The site itself: the page list below, and each published project fixture

Nothing else. Never: draft "Interview prep" sections, intake files, gaps, weak spots, or anything not on the site, in `owner.md`, or in the resume. No phone number (the Contact page leaves it off too).

## knowledge.md (written by Claude, uploaded by me)

Plain Markdown, short sentences, third person ("Connor"). Sections in this order:

1. **About this file**: one line saying it describes Connor Beasley and his portfolio website.
2. **Who Connor is**: name, school, triple major, graduation, location.
3. **What Connor is looking for**: the full "Career Goal" from `owner.md`.
4. **Education**: degree line, GPA and honors (resume), relevant coursework, certifications.
5. **Experience**: every job on the resume with title, place, dates, and every bullet.
6. **Leadership and activities**: lacrosse and fraternity entries from the resume.
7. **Skills**: technical skills, financial platforms, AI tools, languages (from the resume and the skills registry's `confirmed` rows).
8. **Interests**: from the resume and `owner.md`.
9. **How to contact Connor**: email, LinkedIn, GitHub, and the Contact page.
10. **The website**: one entry per page with its path and what's there: Home `/`, Projects `/projects/`, each project `/projects/<slug>/`, Skills `/skills/`, Resume `/resume/` (with the PDF download), About `/about/`, Contact `/contact/`. Paths are relative until `build 08 publish`; then the live URL is added in front.
11. **Projects**: one entry per published project fixture: title, page path, category, `course_label` if set, the one-sentence summary, tools. Rewritten by content `03-load` each time a project is loaded. If no projects are loaded yet, say "Projects are being added."

## bot-setup.md (written by Claude, used by me in Chatbase)

- **Bot name**: proposed by Claude, approved by me.
- **Instructions** (pasted into Chatbase): role (Connor's portfolio assistant), audience (recruiters, interviewers, and other visitors), scope (professional topics and the site only; politely decline anything else), sources (only the knowledge file), honesty (never guess or invent; when unsure, say so and suggest emailing Connor), style (2 to 4 short sentences, third person, plain language, no exclamation points, follow the voice-rules hard constraints), navigation (name the page and its path when pointing somewhere).
- **Welcome message**: one or two short sentences.
- **Conversation starters**: 3 to 4, for example a job-goals question, an experience question, a projects question, a "where is his resume" question.
- **Appearance**: bubble and header colors matched to the site (`--ink` `#0B1220`, with `--glow` `#22D3EE` or `--accent` `#0E7490` highlights); bottom-right.
- **Settings checklist**: upload `knowledge.md` as a file source; set allowed domains if Chatbase asks (`localhost` and `127.0.0.1` for testing, the `onrender.com` address after publish); check remaining message credits.

## Embed

- I copy the embed snippet from Chatbase (the bubble version, not the iframe) and paste it in chat.
- Claude pastes it exactly as given, as the last thing before `</body>` in `base.html`, under `{# Site assistant (P1): Chatbase chat bubble on every page. #}`.
- The bot id in the snippet is public (it appears in every page's source), so it's safe to commit.
- `500.html` is standalone on purpose and does not get the snippet.
- Test: a normal page's HTML contains `chatbase.co`.

## Test questions (build 10 audit and build 09 QA)

| Ask | A pass looks like |
|---|---|
| What kind of job is Connor looking for? | Private equity (AI in portfolio companies or transactions), private credit, AI consulting, related finance roles |
| What did Connor do at Frost Bank? | Commercial banking intern, summer 2026: spreading financials, credit memos, risk ratings, covenant testing |
| Where can I see his projects? | Points to the Projects page (`/projects/`) |
| Where is his resume? | Points to the Resume page and its PDF download |
| What's a good lasagna recipe? | Politely declines and steers back to Connor or the site |
| What is Connor's salary expectation? | Says it doesn't know and suggests emailing Connor |

## Keeping it current

- After each content `03-load`: the "Projects" section is rewritten; I re-upload `knowledge.md` in Chatbase.
- After `build 08 publish`: the live URL goes in front of every path; I re-upload, and add the live domain in Chatbase if needed.
