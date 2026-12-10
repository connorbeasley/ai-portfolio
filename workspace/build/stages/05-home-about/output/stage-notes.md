# Build 05: Home and About
Status: approved
Date: 2026-12-10

## What changed
- Home page: dark hero with a faint CSS grid pattern ("AI PORTFOLIO", name, one-sentence site description, View projects and Resume buttons), Featured projects (reuses the build 04 card), "What I work with" skill chips ranked by how many published projects use them, and a dark call-to-action band
- About page: profile page modeled on my professor's example site. Profile hero ("CB" initials badge until a headshot arrives, name, degree line, email, LinkedIn, Waco, Texas), four "About me" cards (Background, Why AI, What I'm looking for, Outside the classroom), Education card, Resume and Contact buttons
- Bootstrap Icons (pinned 1.11.3) and an icon before each nav link
- Meta description now matches the Home hero sentence
- New facts from you recorded in `owner.md`: your Background and Outside the classroom text, the fraternity roles, extra interests, and your current Career Center title (Senior Data Analyst Assistant), also updated on the Resume page
- 5 new tests (37 total)

## Files touched
- `portfolio/views.py`, `portfolio/tests.py`
- `portfolio/templates/portfolio/index.html`, `about.html` (replaced placeholders), `base.html` (icons stylesheet, nav icons, meta description), `resume.html` (job title)
- `static/css/site.css` (`--grid-line` token in `:root`; section 10)
- `workspace/_config/owner.md`

## Audit
| Check | Result |
|---|---|
| Facts | PASS: Background and Outside the classroom are your words; Why AI and What I'm looking for use only `owner.md` facts; hero and Education match `owner.md` |
| Voice | PASS: no em dashes or banned words on either page (your exclamation point is allowed outside project pages) |
| Featured | PASS: published featured projects only; falls back to the first 3 when none are featured (tests) |
| Routes | PASS: hero buttons reach Projects and Resume; every card reaches its detail page |
| Length | PASS: 289 words in the four cards (limit 300) |
| Profile flow | PASS: hero, About me cards in order, Education, buttons |
| Photos | PASS: no photos yet; the initials badge shows and there are no broken images |
| Icons | PASS: stylesheet loads (200); all 19 icons are `aria-hidden="true"` next to visible text |
| Motion | PASS: card hover lift is CSS only and off under `prefers-reduced-motion` |
| Mobile | PASS: confirmed by you |
| Tests | PASS: 37 tests; every page returns 200 with DEBUG off and a bad URL shows the styled 404 |

## Decisions
- **Hero sentence:** "Projects from my AI course: automations, AI agents, generative media, machine learning, and a Django web app." If any of those categories has no published project at deploy time, trim it (QA checks).
- **Top skills:** only skills used by at least one published project, so the list grows as projects load.
- **Your copy:** used word for word, with only the spelling of "philanthropy" fixed.

## Manual test steps
1. `/`: hero, Featured projects, What I work with, call-to-action band
2. `/about/`: profile hero, four cards, Education, buttons
3. Navbar icons on every page; at 375px the About hero stacks and centers

## Open questions / TODOs
- Headshot and 1 to 2 interest photos: drop them in `workspace/content/raw/_site/` and I'll swap in the photo for the badge and add the interest photo to "Outside the classroom".
- Your resume PDF still says "Data Analyst Assistant"; update it to "Senior Data Analyst Assistant" when you can.
