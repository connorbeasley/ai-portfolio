# Build 06: Skills, Resume, Contact
Status: approved
Date: 2026-12-10

## What changed
- Skills page: skills grouped by category in the fixed order (AI tools, Frameworks and libraries, Languages, Platforms and dev tools, Concepts), empty categories hidden; each skill card has an anchor id, its note if set, and "Used in" links to published projects. `:target` highlight when a chip links to a card (CSS only)
- Resume page: Download PDF and View projects buttons; Highlights, Experience, Education (with honors and certifications) from `owner.md`; "AI projects" list of published projects; embedded PDF on tablet and desktop
- Contact page: Email, LinkedIn, GitHub cards. The email button copies the address to the clipboard and shows "Copied" (your request; the site's one approved custom script). No form
- Removed the "Interviewing me?" line from the Contact spec (your call)
- 6 new tests (32 total)

## Files touched
- `portfolio/views.py`, `portfolio/tests.py`
- `portfolio/templates/portfolio/skills.html`, `resume.html`, `contact.html` (replaced placeholders)
- `static/css/site.css` (section 9)
- `workspace/_config/code-conventions.md` (rule 6), `workspace/_config/design-system.md` (accessibility), `06-skills-resume-contact/CONTEXT.md` (Contact audit row), `references/pages-spec.md` (email button, removed line)

## Audit
| Check | Result |
|---|---|
| Skill groups | PASS: five headings in the fixed order; empty categories hidden (test) |
| Used in | PASS: published projects only, linked to detail pages (test) |
| Anchors | PASS: every skill card has `id="<slug>"`; you confirmed the Django card highlights |
| Chips round trip | PASS: all 8 Pickleball chips match a skill card id |
| Resume file | PASS: with DEBUG off after `collectstatic`, the PDF returns 200 `application/pdf` |
| Resume fallback | PASS: embedded PDF hidden below `md`; Download PDF always visible (you confirmed at 375px) |
| Contact | PASS: Copy email copies and shows "Copied" (you confirmed); LinkedIn and GitHub open in a new tab with `rel="noopener"` |
| Facts | PASS: every resume and contact line matches `owner.md` |
| Tests | PASS: 32 tests |

## Decisions
- **Copy email instead of a mail link** (your choice): more reliable for people on webmail. About 15 commented lines; screen readers hear "Email address copied"; if the browser blocks the clipboard, the button says "Copy failed" and the address is still visible. Documented as the one custom-script exception.
- **Honors and certifications** added to the resume's Education section (promised in setup).
- **Skill order** reuses `Skill.CATEGORY_ORDER` from build 04, so the Skills page and the project chips always agree.

## Manual test steps
1. `/skills/`: five category sections; Chatbase shows its note; Django shows "Used in: Waco Regional Pickleball League App"
2. On the Pickleball page, click the Django chip: the Django card on the Skills page is outlined
3. `/resume/`: Download PDF downloads the file; the PDF shows below on desktop
4. `/contact/`: Copy email, then paste: your address
5. At 375px: cards stack, no sideways scroll, PDF embed hidden

## Open questions / TODOs
- None.
