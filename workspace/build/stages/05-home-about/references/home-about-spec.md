# Home and About Spec

## Home (`/`, name `index`)

Goal: in 10 seconds a visitor knows who I am, what I build, and where to click. In the interview, this is the first screen.

Sections, top to bottom:

1. **Hero** (dark, full width)
   - Small mono label: "AI PORTFOLIO"
   - My name as the largest text on the site
   - Headline from `owner.md`
   - One sentence: what this site is ("Projects from my AI course: automations, AI agents, generative media, machine learning, and the Django apps that tie them together." Adjust the list to match the categories that actually have published projects.) This stage also copies the final sentence into the `<meta name="description">` in `base.html` (the Dec 8 no-headline decision in `owner.md`).
   - Buttons: "View projects" (primary) and "Resume" (outline)

2. **Featured projects** (light)
   - h2 "Featured projects"
   - Up to 3 project cards (same card component as the Projects page)
   - Link: "See all projects"

3. **What I work with** (light alt background)
   - h2 "What I work with"
   - Up to 12 skill chips, chosen as the skills used by the most published projects (count `projects`), each linking to `/skills/#skill-<slug>`
   - Link: "All skills"

4. **Call to action** (dark band)
   - One line: "Want to talk about any of these projects?"
   - Buttons: "Contact me" and "About me"

The view passes `featured_projects` and `top_skills`. Count skills with `annotate(Count('projects', filter=Q(projects__is_published=True)))`, then order by that count, then name. Add a one-line comment explaining the query.

## About (`/about/`, name `about`): the profile page

Modeled on the Profile page of my professor's example site (https://allaboutmeproject.onrender.com/): a photo-and-contact hero, then a column of "About me" cards, then Education. Keep it that simple first. CSS-only polish (see design-system "Motion") is fine; nothing that needs JavaScript.

### 1. Profile hero (replaces the page header band on this page)
- Dark, full width (design-system "Profile hero").
- Left: round headshot from `static/img/owner/`, alt "Photo of Connor Beasley". If there's no headshot file yet, the "CB" initials badge.
- Right: `<h1>` "Connor Beasley"; under it the degree line from `owner.md` "Education" (this is the About subtitle from the Dec 8 no-headline decision); then three contact lines, each with an icon: email (mailto link), LinkedIn (new tab, `rel="noopener"`, visually hidden "(opens in new tab)"), location ("Waco, Texas", plain text). No phone.
- Below `md`: stacked and centered.

### 2. "About me" section
`<h2>` with an icon, then bio cards (design-system "Bio card"), in this order. Each card: icon + `<h3>`, then one short paragraph written from `owner.md`:

| Card heading | Source in `owner.md` | Photo |
|---|---|---|
| Background | "Who I am in one sentence", Identity (school, triple major, graduation) | No |
| Why AI | "Why I took this AI course" | No |
| What I'm looking for | "Career Goal" (all of it, including my Dec 9 words: PE, private credit, AI consulting, related finance roles, owning a firm one day) | No |
| Outside the classroom | "Something outside school" (lacrosse captain and president, backpacking, Carolina Panthers) | Yes: an interest photo, if provided |

If I provide a second interest photo, it goes on the "Why AI" or "Background" card (ask me which). A card with no photo is text only, full width.

### 3. "Education" section
`<h2>` with an icon, then one white card: the degree line; honors line; certifications line; relevant coursework as chips (static chips, not links).

### 4. Buttons
"Resume" (primary) and "Contact" (outline) under the Education card.

### Rules
- Copy follows `voice-rules.md` (Home/About register: a little warmer, still professional). Checkpoint: show me all card text in chat before it goes in the template.
- Every fact comes from `owner.md`. Nothing invented.
- About copy lives directly in the template (it changes rarely). No new model.
- Photos: copy from `workspace/content/raw/_site/` to `static/img/owner/` with clean names (`headshot.jpg`, `interest-1.jpg`, `interest-2.jpg`). Flag anything over 1 MB or wider than 2000px. Each photo gets specific alt text (what it shows), confirmed with me.

## Icons and nav (this stage)

- Add the Bootstrap Icons stylesheet to `base.html` right after `{% bootstrap_css %}`, pinned to an exact version (`bootstrap-icons@1.11.3` from cdn.jsdelivr.net).
- Add an icon before each nav link (Projects, Skills, Resume, About, Contact), like the professor's site. Icons are `aria-hidden="true"`.
- Use icons on the About page as described above. Keep icon markup to a plain `<i class="bi bi-..." aria-hidden="true"></i>` so the icon set is easy to swap later.
