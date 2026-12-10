# Build 05: Home and About

Build the Home page (first impression, routes people to projects) and the About page (a profile page modeled on my professor's example site: photo and contact hero, "About me" cards, Education). Also adds Bootstrap Icons and nav icons.

## Inputs

| Source | File/Location | Section/Scope | Why |
|---|---|---|---|
| Reference | `references/home-about-spec.md` | Full file | What each page shows |
| Config | `../../../_config/owner.md` | "Identity", "Links", "About Me", "Education", "Career Goal" | The only source of facts about me |
| Config | `../../../_config/voice-rules.md` | Full file | All page copy |
| Config | `../../../_config/design-system.md` | "Icons", "Motion", "Components" (Home hero, Profile hero, Bio card, Project card, buttons), "Accessibility and Responsive Rules" | Visual rules |
| Photos | `../../../content/raw/_site/` | Headshot and interest photos (not the resume) | About page images |
| Assignment | `../../../shared/assignment.md` | R1, R2 | Required pages |

## Process

1. If `owner.md` still has placeholders this stage needs, stop and tell me to run `setup`.
2. Draft the About card copy from `owner.md` facts. Checkpoint: show me the copy in chat and wait for edits before putting it in the template.
3. Copy photos to `static/img/owner/`; confirm alt text with me. If the headshot isn't there yet, use the initials badge and note it.
4. Add Bootstrap Icons to `base.html` and icons to the nav links.
5. Build the Home view and template.
6. Build the About view and template with the approved copy.
7. Add tests. Run the audit. Write `output/stage-notes.md`. Stop.

## Audit

| Check | Pass condition |
|---|---|
| Facts | Every fact about me on both pages appears in `owner.md`; nothing invented |
| Voice | Copy passes every hard constraint in `voice-rules.md` (search for em dashes and banned words) |
| Featured | Home shows projects with `featured = True`, published only, by `order`; if none are featured it shows the first 3 |
| Routes | Home's buttons reach Projects and Resume; every project card reaches its detail page |
| Length | About page card text is under 300 words in total |
| Profile flow | About shows, in order: profile hero (photo or initials badge, name, degree line, email, LinkedIn, location), "About me" cards (Background, Why AI, What I'm looking for, Outside the classroom), Education card, Resume and Contact buttons |
| Photos | Every photo has specific alt text and loads; a missing photo shows the initials badge or a text-only card, never a broken image |
| Icons | Bootstrap Icons load; every icon is `aria-hidden="true"` and sits next to visible text; nav links have icons |
| Motion | Hover effects are CSS only and switch off under `prefers-reduced-motion` |
| Mobile | Hero text and buttons fit at 375px; buttons stack full width |
| Tests | Home lists only published featured projects; About returns 200 and contains my name, my email link, and the four card headings |

## Outputs

| Artifact | Location | Format |
|---|---|---|
| Views, templates, CSS additions, tests | `portfolio/`, `static/css/site.css` | Code |
| Approved About copy | In the template | HTML |
| Stage notes | `output/stage-notes.md` | Format in `../../CONTEXT.md` |
